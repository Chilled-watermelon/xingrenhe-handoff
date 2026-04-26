#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task 2 — Axiom Realignment: Mass Separation Test

验证"认知论公理（Epistemic Axiom）"能否让 Ground Truth 段落与背景噪音
在质量 m 上产生显著分离。

两个公理对比：
  OLD  (Task 2 遗留): "Connecting multiple pieces of evidence is essential
                        to answer complex questions."
  NEW  (Epistemic)  : "Factual statements containing explicit entities,
                        historical dates, geographic locations, and objective
                        relational connections possess the highest structural
                        importance."

断言：新公理下 GT.m_mean 必须显著高于 Noise.m_mean，且差值 > 0.01。
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import List, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

DATA_DIR = PROJECT_ROOT / "data"

# ── 公理定义 ──────────────────────────────────────────────────────────────────
AXIOM_OLD = (
    "Connecting multiple pieces of evidence is essential to answer complex questions."
)

EPISTEMIC_AXIOM = (
    "Factual statements containing explicit entities, historical dates, "
    "geographic locations, and objective relational connections possess "
    "the highest structural importance."
)

N_GT    = 5   # GT 样本数
N_NOISE = 5   # 噪音样本数


# ── 文本匹配工具 ──────────────────────────────────────────────────────────────

def _tokenize(text: str) -> set[str]:
    return set(re.sub(r"[^a-z0-9\s]", " ", text.lower()).split())


def word_recall(support_text: str, particle_text: str) -> float:
    sw = _tokenize(support_text)
    pw = _tokenize(particle_text)
    if not sw:
        return 0.0
    return len(sw & pw) / len(sw)


def find_best_gt_particle(
    particles: List[dict],
    support_text: str,
    min_recall: float = 0.25,
) -> Tuple[dict, float] | None:
    best: Tuple[dict, float] | None = None
    for p in particles:
        r = word_recall(support_text, p["raw_text"])
        if r >= min_recall and (best is None or r > best[1]):
            best = (p, r)
    return best


def collect_gt_and_noise(
    particles: List[dict],
    qa_items: List[dict],
    n_gt: int = N_GT,
    n_noise: int = N_NOISE,
) -> Tuple[List[dict], List[dict]]:
    """Return (gt_particles, noise_particles) with no overlap."""
    gt_ids: set[str] = set()
    gt_particles: List[dict] = []

    for qa in qa_items:
        for sup_text in qa["supporting_paragraph_texts"]:
            result = find_best_gt_particle(particles, sup_text)
            if result is not None:
                p, recall = result
                if p["particle_id"] not in gt_ids:
                    gt_ids.add(p["particle_id"])
                    gt_particles.append((p, recall, sup_text[:60]))
                    if len(gt_particles) >= n_gt:
                        break
        if len(gt_particles) >= n_gt:
            break

    # Noise: particles with minimal overlap with ANY GT support text
    all_support_texts = [s for qa in qa_items for s in qa["supporting_paragraph_texts"]]

    def max_support_recall(particle: dict) -> float:
        return max((word_recall(s, particle["raw_text"]) for s in all_support_texts), default=0.0)

    noise_candidates = [
        (p, max_support_recall(p))
        for p in particles
        if p["particle_id"] not in gt_ids
    ]
    noise_candidates.sort(key=lambda x: x[1])          # lowest overlap first
    noise_particles = [(p, s, p["raw_text"][:60]) for p, s in noise_candidates[:n_noise]]

    return gt_particles, noise_particles


# ── 主程序 ────────────────────────────────────────────────────────────────────

def main() -> None:
    print("=" * 70)
    print("Task 2 — Axiom Realignment: Mass Separation Test")
    print("=" * 70)

    # 1. 加载快照和 QA
    snap_path = DATA_DIR / "memory_snapshot_musique_50k.json"
    qa_path   = DATA_DIR / "task2_sandbox_qa.json"

    if not snap_path.exists():
        raise FileNotFoundError("Run build_musique_sandbox.py + run_task2_stage1.py first.")

    snap     = json.loads(snap_path.read_text(encoding="utf-8"))
    particles: List[dict] = snap["particles"]
    qa_items: List[dict]  = json.loads(qa_path.read_text(encoding="utf-8"))

    print(f"Snapshot  : {len(particles)} particles")
    print(f"QA items  : {len(qa_items)} questions")

    # 2. 选取样本
    gt_triplets, noise_triplets = collect_gt_and_noise(particles, qa_items)

    if len(gt_triplets) < N_GT:
        print(f"[WARN] Only found {len(gt_triplets)} GT particles (target={N_GT}).")
    if len(noise_triplets) < N_NOISE:
        print(f"[WARN] Only found {len(noise_triplets)} noise particles (target={N_NOISE}).")

    gt_texts    = [p["raw_text"] for p, _, _ in gt_triplets]
    noise_texts = [p["raw_text"] for p, _, _ in noise_triplets]

    print(f"\nSelected {len(gt_texts)} GT + {len(noise_texts)} Noise particles for axiom test.")

    # 3. 初始化评估器
    print("\nLoading AxiomaticEvaluator …")
    from appraisal.evaluator import AxiomaticEvaluator  # READ-ONLY physical engine
    evaluator = AxiomaticEvaluator()
    print(f"  Model: {evaluator.loaded_model_name}")

    # 4. 计算 m：旧公理 vs 新公理
    print("\nComputing m with OLD axiom …")
    old_m_gt    = [evaluator.compute_m(t, AXIOM_OLD) for t in gt_texts]
    old_m_noise = [evaluator.compute_m(t, AXIOM_OLD) for t in noise_texts]

    print("Computing m with EPISTEMIC AXIOM …")
    new_m_gt    = [evaluator.compute_m(t, EPISTEMIC_AXIOM) for t in gt_texts]
    new_m_noise = [evaluator.compute_m(t, EPISTEMIC_AXIOM) for t in noise_texts]

    # 5. 打印详细对比
    def mean(lst): return sum(lst) / len(lst) if lst else 0.0

    print()
    print("=" * 70)
    print("  Ground Truth Particles — m 对比")
    print("-" * 70)
    print(f"  {'ID':<14}  {'OLD_m':>7}  {'NEW_m':>7}  {'Δm':>7}  snippet")
    print("-" * 70)
    for i, (p, recall, snippet) in enumerate(gt_triplets):
        om = old_m_gt[i]; nm = new_m_gt[i]
        print(f"  {p['particle_id']:<14}  {om:.5f}  {nm:.5f}  "
              f"{nm-om:+.5f}  [{recall:.2f}✓] {snippet}…")
    print(f"  {'MEAN':<14}  {mean(old_m_gt):.5f}  {mean(new_m_gt):.5f}  "
          f"{mean(new_m_gt)-mean(old_m_gt):+.5f}")

    print()
    print("  Background Noise Particles — m 对比")
    print("-" * 70)
    print(f"  {'ID':<14}  {'OLD_m':>7}  {'NEW_m':>7}  {'Δm':>7}  snippet")
    print("-" * 70)
    for i, (p, overlap, snippet) in enumerate(noise_triplets):
        om = old_m_noise[i]; nm = new_m_noise[i]
        print(f"  {p['particle_id']:<14}  {om:.5f}  {nm:.5f}  "
              f"{nm-om:+.5f}  [overlap={overlap:.2f}] {snippet}…")
    print(f"  {'MEAN':<14}  {mean(old_m_noise):.5f}  {mean(new_m_noise):.5f}  "
          f"{mean(new_m_noise)-mean(old_m_noise):+.5f}")

    # 6. 分离度量
    gap_old = mean(old_m_gt)  - mean(old_m_noise)
    gap_new = mean(new_m_gt)  - mean(new_m_noise)
    relative_boost = (gap_new / max(abs(gap_old), 1e-9) - 1.0) * 100.0

    print()
    print("=" * 70)
    print("  质量分离度 (m_GT_mean − m_Noise_mean)")
    print(f"  OLD axiom  gap : {gap_old:+.5f}")
    print(f"  NEW axiom  gap : {gap_new:+.5f}")
    print(f"  Δgap boost     : {relative_boost:+.1f}%")
    print()

    # 7. 断言
    GAP_THRESHOLD = 0.01    # GT must be > 0.01 above noise
    BOOST_THRESHOLD = 0.0   # new gap must be at least as good as old

    assertion_gap   = gap_new > GAP_THRESHOLD
    assertion_boost = gap_new >= gap_old

    if assertion_gap and assertion_boost:
        print("✅  PASS — 质量分离验证通过！")
        print(f"    GT.m_mean={mean(new_m_gt):.5f}  "
              f"Noise.m_mean={mean(new_m_noise):.5f}  "
              f"gap={gap_new:.5f} > {GAP_THRESHOLD}")
        print()
        print("⚡  认知论公理已激活引力场。")
        print("    下一步: 重建 50k 快照（新公理）+ 解封印满血大决战！")
        passed = True
    else:
        print("❌  FAIL — 质量分离不足。")
        if not assertion_gap:
            print(f"    gap={gap_new:.5f} ≤ threshold={GAP_THRESHOLD}")
        if not assertion_boost:
            print(f"    new_gap={gap_new:.5f} < old_gap={gap_old:.5f}")
        print("    需要重新审视公理设计或模型配置。")
        passed = False

    # 8. 诊断：预测 Step 3 物理参数
    if passed:
        print()
        print("-" * 70)
        print("  Step 3 物理参数预测（基于新公理 m 分布）")
        all_new_m = new_m_gt + new_m_noise
        m_mean_new = mean(all_new_m)
        v_mean = mean([p["physics"]["v"] for p, *_ in gt_triplets + noise_triplets])
        print(f"  新公理 m_mean(sample) = {m_mean_new:.5f}")
        print(f"  v_mean(sample)        = {v_mean:.5f}")
        for gamma_test in [1.0, 2.0, 4.0, 8.0]:
            import math, numpy as np
            m_arr = np.array(all_new_m)
            v_arr = np.array([p["physics"]["v"] for p, *_ in gt_triplets + noise_triplets])
            A_arr = np.maximum(1e-4, v_arr - gamma_test * m_arr)
            for dt in [10.0, 50.0, 100.0]:
                r_arr  = np.sqrt((A_arr*dt)/(A_arr*dt+2.0))
                r_gt   = np.array([np.sqrt((max(1e-4, v_mean-gamma_test*m)*dt)/
                                           (max(1e-4, v_mean-gamma_test*m)*dt+2.0))
                                   for m in new_m_gt])
                r_noise= np.array([np.sqrt((max(1e-4, v_mean-gamma_test*m)*dt)/
                                           (max(1e-4, v_mean-gamma_test*m)*dt+2.0))
                                   for m in new_m_noise])
                r_sep  = float(r_noise.mean() - r_gt.mean())
                status = "★" if r_sep > 0.15 else ("✓" if r_sep > 0.05 else "✗")
                if r_sep > 0.05:
                    print(f"  {status} gamma={gamma_test:.1f} dt={dt:>5.0f}: "
                          f"r_GT={r_gt.mean():.3f}  r_Noise={r_noise.mean():.3f}  "
                          f"Δr={r_sep:.3f}")

    print("=" * 70)
    return passed


if __name__ == "__main__":
    main()
