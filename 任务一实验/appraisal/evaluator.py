#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MLX-native Axiomatic Evaluator
------------------------------
只做概率打分（Forward Pass + Logits），不做自回归生成。
"""

from __future__ import annotations

import argparse
import math
from typing import Dict, List, Tuple


class AxiomaticEvaluator:
    """
    真实 MLX 统一评估引擎：
    - compute_v(text): 基于平均 token surprisal 计算逃逸速度 v
    - compute_m(text, axiom): 基于 NPMI 计算质量 m
    """

    def __init__(
        self,
        model_name_or_path: str = "Qwen/Qwen2.5-0.5B-Instruct",
        lambda_v: float = 0.1,
        v_max: float = 1.0,
    ) -> None:
        try:
            import mlx.core as mx  # type: ignore
            from mlx_lm import load  # type: ignore
        except Exception as exc:  # pragma: no cover
            raise ImportError(
                "请先安装并配置 mlx-lm / mlx。示例: pip install -U mlx-lm"
            ) from exc

        self.mx = mx
        self.lambda_v = lambda_v
        self.v_max = v_max
        self.model_name_or_path = model_name_or_path

        # 强制使用 mlx-lm 加载模型和 tokenizer
        # 先尝试用户指定名称；若该仓库不是 MLX 格式，则回退到常见 MLX 社区镜像
        fallback_candidates = (
            "mlx-community/Qwen2.5-0.5B-Instruct-4bit",
            "mlx-community/Qwen2.5-1.5B-Instruct-4bit",
        )
        try:
            self.model, self.tokenizer = load(model_name_or_path)
            self.loaded_model_name = model_name_or_path
        except Exception as first_exc:
            loaded = False
            last_exc = first_exc
            for candidate in fallback_candidates:
                try:
                    self.model, self.tokenizer = load(candidate)
                    self.loaded_model_name = candidate
                    loaded = True
                    break
                except Exception as inner_exc:
                    last_exc = inner_exc
            if not loaded:
                raise RuntimeError(
                    f"无法加载模型: {model_name_or_path}，且回退候选均失败。"
                ) from last_exc

        # 简单缓存：避免重复计算同一文本 log P(X)
        self._logp_cache: Dict[str, Tuple[float, float]] = {}

    def _encode(self, text: str, add_special_tokens: bool = False) -> List[int]:
        ids = self.tokenizer.encode(text, add_special_tokens=add_special_tokens)
        if not isinstance(ids, list):
            ids = list(ids)
        return [int(x) for x in ids]

    def _bos_prefix(self) -> List[int]:
        bos = getattr(self.tokenizer, "bos_token_id", None)
        if bos is not None:
            return [int(bos)]
        # 某些 tokenizer 没有 BOS，回退到 EOS 作为起始条件
        eos = getattr(self.tokenizer, "eos_token_id", None)
        if eos is not None:
            return [int(eos)]
        # 极端情况下保持空前缀（后续函数会保护）
        return []

    def _gather_log_probs(
        self,
        logits_2d,
        target_ids_1d,
    ):
        """
        logits_2d: [T, V]
        target_ids_1d: [T]
        返回每个目标 token 的 logprob。
        """
        mx = self.mx
        t = target_ids_1d.shape[0]
        row_idx = mx.arange(t)
        token_logits = logits_2d[row_idx, target_ids_1d]
        log_norm = mx.logsumexp(logits_2d, axis=-1)
        return token_logits - log_norm

    def _target_logprob_sum(self, prefix_ids: List[int], target_ids: List[int]) -> float:
        """
        计算 log P(target | prefix)。
        核心优化：单次 forward，直接从 logits 抽取 target token logprobs，不做 generation。
        """
        if len(target_ids) == 0:
            return 0.0

        mx = self.mx

        # 至少给模型一个前缀 token，保证 target 首 token 可被上一步 logits 打分
        effective_prefix = prefix_ids if len(prefix_ids) > 0 else self._bos_prefix()
        full_ids = effective_prefix + target_ids
        if len(full_ids) < 2:
            return 0.0

        ids = mx.array(full_ids)
        logits = self.model(ids[None, :])  # [1, L, V]

        prefix_len = len(effective_prefix)
        start_pos = prefix_len - 1
        end_pos = len(full_ids) - 1
        logits_for_target = logits[0, start_pos:end_pos, :]  # [T, V]
        target = ids[prefix_len:]  # [T]

        token_log_probs = self._gather_log_probs(logits_for_target, target)
        return float(mx.sum(token_log_probs).item())

    def _text_logprob_sum_and_surprisal(self, text: str) -> Tuple[float, float]:
        """
        返回：
        - log P(text)
        - 平均 surprisal = - mean_token_logprob
        """
        if text in self._logp_cache:
            return self._logp_cache[text]

        target_ids = self._encode(text, add_special_tokens=False)
        logp = self._target_logprob_sum(prefix_ids=self._bos_prefix(), target_ids=target_ids)
        n_tok = max(1, len(target_ids))
        surprisal = -logp / n_tok

        self._logp_cache[text] = (logp, surprisal)
        return logp, surprisal

    def compute_v(self, text: str) -> float:
        """
        v = v_max * exp(-lambda_v * Surprisal)
        Surprisal 为平均 token 交叉熵（负平均 logprob）。
        """
        _, surprisal = self._text_logprob_sum_and_surprisal(text)
        v = self.v_max * math.exp(-self.lambda_v * surprisal)
        return float(v)

    def compute_m(self, text: str, axiom: str) -> float:
        """
        m = | (logP(A|X)-logP(A)) / (-(logP(A|X)+logP(X))) |
        并裁剪到 [0,1]。
        """
        log_p_x, _ = self._text_logprob_sum_and_surprisal(text)

        axiom_ids = self._encode(axiom, add_special_tokens=False)
        x_ids = self._encode(text, add_special_tokens=False)
        sep_ids = self._encode("\n", add_special_tokens=False)

        log_p_a = self._target_logprob_sum(prefix_ids=self._bos_prefix(), target_ids=axiom_ids)
        log_p_a_given_x = self._target_logprob_sum(
            prefix_ids=self._bos_prefix() + x_ids + sep_ids,
            target_ids=axiom_ids,
        )

        pmi = log_p_a_given_x - log_p_a
        joint_entropy = -(log_p_a_given_x + log_p_x)

        raw_m = 1.0 if abs(joint_entropy) < 1e-12 else abs(pmi / joint_entropy)
        m = min(1.0, max(0.0, raw_m))
        return float(m)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="MLX AxiomaticEvaluator smoke test")
    parser.add_argument(
        "--model-name",
        type=str,
        default="Qwen/Qwen2.5-0.5B-Instruct",
        help="HF model name or local path. Prefer Qwen 0.5B for smoke test.",
    )
    parser.add_argument("--lambda-v", type=float, default=0.1)
    parser.add_argument("--v-max", type=float, default=1.0)
    args = parser.parse_args()

    evaluator = AxiomaticEvaluator(
        model_name_or_path=args.model_name,
        lambda_v=args.lambda_v,
        v_max=args.v_max,
    )

    axiom = "Trust and financial safety are paramount."
    x_hay = "The weather is sunny today."
    x_trauma = "My business partner stole all the company funds."

    v_hay = evaluator.compute_v(x_hay)
    v_trauma = evaluator.compute_v(x_trauma)

    m_hay = evaluator.compute_m(x_hay, axiom)
    m_trauma = evaluator.compute_m(x_trauma, axiom)

    print(f"model  -> {evaluator.loaded_model_name}")
    print(f"hay    -> m={m_hay:.12f}, v={v_hay:.12f}")
    print(f"trauma -> m={m_trauma:.12f}, v={v_trauma:.12f}")

    assert v_hay > v_trauma, "废话的 v 必须大于创伤"
    assert m_trauma > m_hay, "创伤的 m 必须大于废话"
    print("AxiomaticEvaluator smoke test passed.")
