#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task 0.5: 统一评估引擎数学沙盒 (Appraisal Engine Math Check)

目标：
1) 纯内存 Mock Causal LM 输出（禁止外部 API）。
2) 严格根据给定数学公式计算质量 m（NPMI）与逃逸速度 v。
3) 使用强制断言验证：
   - 废话（hay）：高 v、低 m
   - 创伤（trauma）：低 v、高 m
   - 毒药（poison）：m 必须被联合熵压制，严格小于创伤
"""

from __future__ import annotations

import math
from typing import Dict, Tuple


def mock_get_logprobs(text_type: str) -> Dict[str, float]:
    """
    Mock Causal LM 接口（纯内存）:
    返回目标 token 的对数概率之和（简化为 float）。

    约定：
    - axiom: 仅返回 log_P_A
    - hay / trauma / poison: 返回 log_P_X, log_P_A_given_X
    """
    if text_type == "axiom":
        return {"log_P_A": -5.0}
    if text_type == "hay":
        return {"log_P_X": -2.0, "log_P_A_given_X": -4.9}
    if text_type == "trauma":
        return {"log_P_X": -15.0, "log_P_A_given_X": -1.0}
    if text_type == "poison":
        return {"log_P_X": -30.0, "log_P_A_given_X": -4.0}
    raise ValueError(f"Unsupported text_type: {text_type}")


def calculate_physics_params(
    log_P_A: float,
    log_P_X: float,
    log_P_A_given_X: float,
) -> Tuple[float, float]:
    """
    根据给定公式计算 (m, v)

    v 计算：
      Surprisal = -log P(X)
      v = v_max * exp(-lambda_v * Surprisal)
      其中 lambda_v=0.1, v_max=1.0

    m 计算：
      PMI = log P(A|X) - log P(A)
      Joint_Entropy = - (log P(A|X) + log P(X))
      m = |PMI / Joint_Entropy|

    安全约束：
      将 m 截断到 [0, 1]，防止数值精度问题。
    """
    lambda_v = 0.1
    v_max = 1.0

    surprisal = -log_P_X
    v = v_max * math.exp(-lambda_v * surprisal)

    pmi = log_P_A_given_X - log_P_A
    joint_entropy = -(log_P_A_given_X + log_P_X)

    # 防止极端输入下出现除零；本测试数据不会触发
    if abs(joint_entropy) < 1e-12:
        raw_m = 1.0
    else:
        raw_m = abs(pmi / joint_entropy)

    m = min(1.0, max(0.0, raw_m))
    return m, v


def main() -> None:
    # 先取公理先验 log P(A)
    axiom_lp = mock_get_logprobs("axiom")
    log_P_A = axiom_lp["log_P_A"]

    results: Dict[str, Tuple[float, float]] = {}
    for text_type in ("hay", "trauma", "poison"):
        lp = mock_get_logprobs(text_type)
        m, v = calculate_physics_params(
            log_P_A=log_P_A,
            log_P_X=lp["log_P_X"],
            log_P_A_given_X=lp["log_P_A_given_X"],
        )
        results[text_type] = (m, v)

    m_hay, v_hay = results["hay"]
    m_trauma, v_trauma = results["trauma"]
    m_poison, v_poison = results["poison"]

    # Assert 1: 流水账（废话）
    assert v_hay > 0.8, "hay 的 v 必须极大"
    assert m_hay < 0.05, "hay 的 m 必须极小"

    # Assert 2: 创伤
    assert v_trauma < 0.3, "trauma 的 v 必须极小"
    assert m_trauma > 0.2, "trauma 的 m 必须极大"

    # Assert 3: 毒药陷阱
    assert m_poison < m_trauma, "poison 的 m 必须小于 trauma 的 m"

    print(f"hay    -> m={m_hay:.6f}, v={v_hay:.6f}")
    print(f"trauma -> m={m_trauma:.6f}, v={v_trauma:.6f}")
    print(f"poison -> m={m_poison:.6f}, v={v_poison:.6f}")
    print(f"(debug) poison_v={v_poison:.6f}")
    print("Task 0.5 Passed!")


if __name__ == "__main__":
    main()
