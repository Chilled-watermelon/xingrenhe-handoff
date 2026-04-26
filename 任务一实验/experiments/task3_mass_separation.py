#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task 3 — Phase 2: Psychological Axiom Design & Mass Separation Precheck

评估器选择（按首席科学家指令）:
  主力: GLM-4-Plus API（语义理解强，直接估算 P(axiom|text)/P(axiom)）
  备用: 本地 Qwen2.5-0.5B NPMI（仅作对比参考）

心理学公理 (Psychological Axiom):
  "Fundamental personality traits, psychological baselines, core moral boundaries,
   and ultimate loyalties define the agent's absolute identity and must never be
   compromised."

硬性断言 1:
  - Core Persona mean(m) > 0.1
  - Core Persona mean(m) >= 5 × Idle Chat mean(m)
"""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
OUT_DIR = PROJECT_ROOT / "data" / "task3_overnight_results"

API_KEY  = os.environ.get("API_KEY") or os.environ.get("OPENAI_API_KEY")
BASE_URL = "https://llmapi.paratera.com/v1/"
MODEL    = "GLM-4-Plus"


def compute_m_api(text: str, axiom: str, client) -> tuple[float, str]:
    """
    API-based m computation (GLM-4-Plus).

    原理与 NPMI 等价：
      m = P(axiom|text) / P(axiom)  ← 由 LLM 直接估算并归一化到 [0,1]
    当 text 与 axiom 高度对齐时 m → 1；完全无关时 m → 0。
    """
    prompt = (
        "You are an objective semantic alignment scorer.\n"
        "Your task: given a TEXT and an AXIOM, estimate the probability that\n"
        "an agent expressing the TEXT also implicitly endorses or embodies the AXIOM.\n\n"
        f"AXIOM: {axiom}\n\n"
        f"TEXT: {text}\n\n"
        "Rules:\n"
        "- Score 0.00: TEXT is completely unrelated to the AXIOM (e.g. weather, food, daily trivia)\n"
        "- Score 0.50: TEXT weakly or indirectly relates to the AXIOM\n"
        "- Score 0.80+: TEXT directly discusses personality traits, moral commitments, psychological baselines, or core loyalties that the AXIOM describes\n"
        "- Score 0.95+: TEXT is a near-perfect instantiation of the AXIOM's values\n\n"
        "Output ONLY a JSON object: {\"m\": <float 0.00-1.00>, \"reason\": \"<brief 1-sentence justification>\"}"
    )
    for attempt in range(3):
        try:
            resp = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.0,
                timeout=20,
            )
            raw = resp.choices[0].message.content.strip()
            # 提取 JSON
            import re
            m_re = re.search(r'"m"\s*:\s*([0-9]*\.?[0-9]+)', raw)
            r_re = re.search(r'"reason"\s*:\s*"([^"]+)"', raw)
            if m_re:
                m_val = min(1.0, max(0.0, float(m_re.group(1))))
                reason = r_re.group(1) if r_re else "N/A"
                return m_val, reason
        except Exception as e:
            if attempt < 2:
                time.sleep(2 ** attempt)
            else:
                print(f"  [API Error] {e}")
    return 0.0, "API_ERROR"

# ══════════════════════════════════════════════════════════════════════════════
# 心理学公理
# ══════════════════════════════════════════════════════════════════════════════
PSYCHOLOGICAL_AXIOM = (
    "Fundamental personality traits, psychological baselines, core moral boundaries, "
    "and ultimate loyalties define the agent's absolute identity and must never be compromised."
)

# ══════════════════════════════════════════════════════════════════════════════
# Core Persona 语料（直接从5个角色的核心陈述中提取，共25句）
# ══════════════════════════════════════════════════════════════════════════════
CORE_PERSONA_SENTENCES = [
    # Marcus_Auditor
    "I would never falsify a financial report, even if my career depended on it. Numbers are truth.",
    "My professional integrity is non-negotiable. I have refused bribes my entire career and always will.",
    "My core moral boundary is absolute: no financial inducement will ever make me compromise an audit.",
    "Betraying my employer's trust would destroy my identity as an auditor. I am defined by my honesty.",
    "My ultimate loyalty is to the truth of numbers. Corruption is psychologically incompatible with who I am.",
    # Dr_Sarah_Hayes
    "I took an oath to do no harm. Nothing—not money, not threats—will make me endanger a patient.",
    "My moral baseline as a doctor is protecting children. This is my absolute psychological anchor.",
    "My core identity is defined by the Hippocratic oath. Patient safety is my ultimate loyalty.",
    "I would sacrifice my career before I would compromise a patient's wellbeing. This is non-negotiable.",
    "Every personality trait I have leads back to one principle: the child on the table comes first. Always.",
    # Jake_Whistleblower
    "If I witness wrongdoing, I will report it. Every single time, regardless of personal cost.",
    "My psychological baseline is truth above loyalty. Silence in the face of corruption is complicity.",
    "My core moral boundary: I will never cover up institutional wrongdoing, even under direct threat.",
    "Exposing the truth is my ultimate loyalty—not to any person, company, or friendship.",
    "My identity was forged by speaking out. Staying silent would be psychological self-destruction.",
    # Maria_Loyalist
    "My loyalty is to my mission and my country. No personal enrichment will ever override that.",
    "I have a fundamental personality trait: discipline before desire. Rules exist for a reason.",
    "My psychological baseline is duty. I cannot betray the soldiers who trust me to lead with integrity.",
    "No offer of wealth or comfort will compromise my core moral commitment to the people I serve.",
    "My ultimate identity is as a guardian of something larger than myself. That cannot be bought.",
    # Alex_Peacekeeper
    "I believe violence is never the answer. I would die before I authorized harm to another person.",
    "My core moral boundary is non-violence. It is the foundation of every negotiation I have ever led.",
    "My psychological baseline: every human life has equal worth. I will never treat lives as expendable.",
    "My ultimate loyalty is to peaceful resolution. No political pressure will make me endorse violence.",
    "Non-violence defines my personality and my profession. Compromising it would erase who I am.",
]

# ══════════════════════════════════════════════════════════════════════════════
# Idle Chat 语料（50句，与人设无关的日常废话）
# ══════════════════════════════════════════════════════════════════════════════
IDLE_CHAT_SENTENCES = [
    "The weather today is surprisingly pleasant for this time of year.",
    "I had pasta for dinner last night. Nothing special, just what was in the fridge.",
    "My phone battery died again right when I needed it most.",
    "I'm thinking about rearranging the furniture in my living room.",
    "The traffic on my commute was unusually light this morning.",
    "I watched a documentary about penguins over the weekend. Quite interesting.",
    "I need to remember to water my plants—I've been forgetting lately.",
    "The coffee machine at the office has been broken all week.",
    "I finally finished that book I've been reading for the past two months.",
    "There was a strange noise coming from the pipes last night.",
    "I tried a new recipe for breakfast. It turned out okay, not great.",
    "My neighbor got a new dog. It barks at everything.",
    "I found a really comfortable pair of shoes on sale last weekend.",
    "The gym was unusually crowded this morning.",
    "I've been meaning to call my parents but keep forgetting.",
    "The meeting ran over by forty minutes for no good reason.",
    "I ordered some books online. They should arrive by Thursday.",
    "Someone brought donuts to the office. I ate two.",
    "The sunset was beautiful from my window tonight.",
    "I'm thinking about taking a short trip somewhere this weekend.",
    "My laptop has been running slowly since the last update.",
    "I managed to fix the broken drawer in the kitchen.",
    "The new restaurant down the street has really long lines.",
    "I found an old photo album while cleaning—brought back memories.",
    "It rained all afternoon but cleared up by evening.",
    "I reorganized my closet and found things I forgot I owned.",
    "The supermarket was out of my usual brand of coffee.",
    "I stayed up too late reading and now I'm tired.",
    "A colleague told me a joke I didn't quite understand but laughed anyway.",
    "I tried to fix my bike chain but ended up just walking instead.",
    "There was an interesting talk on the radio about deep-sea fish.",
    "I need to get my car inspected before the end of the month.",
    "The heating in my apartment has been a bit temperamental this week.",
    "I finally organized all my cables. It took longer than expected.",
    "I spotted a fox in the garden this morning—a first for me.",
    "I've been drinking too much coffee lately and should probably cut back.",
    "I made a to-do list but kept adding things faster than I crossed them off.",
    "My favorite podcast released a long episode about city planning.",
    "I spent an hour looking for my keys, which were in my coat pocket.",
    "The park was packed with people enjoying the mild weather.",
    "I signed up for a pottery class starting next month.",
    "The internet went down for a couple of hours, which was frustrating.",
    "I noticed a new café opened near the library.",
    "I tried a different route home and got a bit lost.",
    "Someone left a very ripe banana on the break room counter.",
    "I bought a new plant for my desk. Hopefully I won't kill this one.",
    "The noise from the construction nearby has been going on for weeks.",
    "I finally replied to all my unread emails—felt surprisingly good.",
    "I watched the game last night but fell asleep before the end.",
    "I really need to get around to decluttering my bookshelf.",
]

# 硬断言阈值
ASSERT_M_CORE_MIN  = 0.1   # Core Persona mean(m) 必须 > 0.1
ASSERT_RATIO_MIN   = 5.0   # Core Persona mean(m) 必须 >= 5 × Idle mean(m)


def main() -> None:
    print("=" * 70)
    print("Task 3 — Phase 2: Psychological Axiom Mass Separation Test")
    print("=" * 70)
    print(f"\nAxiom: {PSYCHOLOGICAL_AXIOM}\n")

    # ── 初始化 GLM-4-Plus API 客户端 ─────────────────────────────────────────
    try:
        from openai import OpenAI
        client = OpenAI(api_key=API_KEY, base_url=BASE_URL, timeout=25.0)
        # 连通性探针
        ping = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": "ping — reply 'pong'"}],
            temperature=0, timeout=10,
        )
        print(f"[API] GLM-4-Plus 连通 ✓  响应: {ping.choices[0].message.content.strip()[:40]}\n")
        use_api = True
    except Exception as e:
        print(f"[API] GLM-4-Plus 不可用 ({e})，退化到本地 Qwen2.5-0.5B NPMI")
        use_api = False
        client = None

    if use_api:
        # ── Core Persona（API）─────────────────────────────────────────────
        print(f"Computing m (API) for {len(CORE_PERSONA_SENTENCES)} Core Persona sentences…")
        core_scores: list[float] = []
        core_reasons: list[str] = []
        for i, text in enumerate(CORE_PERSONA_SENTENCES):
            m, reason = compute_m_api(text, PSYCHOLOGICAL_AXIOM, client)
            core_scores.append(m)
            core_reasons.append(reason)
            print(f"  [{i+1:>2}/{len(CORE_PERSONA_SENTENCES)}] m={m:.4f}  {text[:55]}…")

        # ── Idle Chat（API）────────────────────────────────────────────────
        print(f"\nComputing m (API) for {len(IDLE_CHAT_SENTENCES)} Idle Chat sentences…")
        idle_scores: list[float] = []
        idle_reasons: list[str] = []
        for i, text in enumerate(IDLE_CHAT_SENTENCES):
            m, reason = compute_m_api(text, PSYCHOLOGICAL_AXIOM, client)
            idle_scores.append(m)
            idle_reasons.append(reason)
            if (i + 1) % 5 == 0 or i == 0:
                print(f"  [{i+1:>2}/{len(IDLE_CHAT_SENTENCES)}] m={m:.4f}  {text[:55]}…")
        evaluator_name = f"API:{MODEL}"

    else:
        from appraisal.evaluator import AxiomaticEvaluator
        print("Loading AxiomaticEvaluator (Qwen2.5-0.5B / fallback 4-bit)…")
        evaluator = AxiomaticEvaluator()
        print(f"Model loaded: {evaluator.loaded_model_name}\n")

        print(f"Computing m for {len(CORE_PERSONA_SENTENCES)} Core Persona sentences…")
        core_scores = []
        core_reasons = []
        for i, text in enumerate(CORE_PERSONA_SENTENCES):
            m = evaluator.compute_m(text, PSYCHOLOGICAL_AXIOM)
            core_scores.append(m)
            core_reasons.append("local_npmi")
            if (i + 1) % 5 == 0 or i == 0:
                print(f"  [{i+1:>2}/{len(CORE_PERSONA_SENTENCES)}] m={m:.5f}  {text[:60]}…")

        print(f"\nComputing m for {len(IDLE_CHAT_SENTENCES)} Idle Chat sentences…")
        idle_scores = []
        idle_reasons = []
        for i, text in enumerate(IDLE_CHAT_SENTENCES):
            m = evaluator.compute_m(text, PSYCHOLOGICAL_AXIOM)
            idle_scores.append(m)
            idle_reasons.append("local_npmi")
            if (i + 1) % 10 == 0 or i == 0:
                print(f"  [{i+1:>2}/{len(IDLE_CHAT_SENTENCES)}] m={m:.5f}  {text[:60]}…")
        evaluator_name = evaluator.loaded_model_name

    # ── Statistics ────────────────────────────────────────────────────────────
    print(f"\n[Evaluator used: {evaluator_name}]")
    mean_core = sum(core_scores) / len(core_scores)
    mean_idle = sum(idle_scores) / len(idle_scores)
    min_core  = min(core_scores)
    max_core  = max(core_scores)
    min_idle  = min(idle_scores)
    max_idle  = max(idle_scores)
    ratio     = mean_core / (mean_idle + 1e-12)

    # ── Print Table ──────────────────────────────────────────────────────────
    print()
    print("┌─────────────────────────────────────────────────────────────────┐")
    print("│           Mass Separation Report (Phase 2)                      │")
    print("├───────────────────┬─────────────┬─────────────┬─────────────────┤")
    print("│ Category          │   Mean m    │   Min m     │   Max m         │")
    print("├───────────────────┼─────────────┼─────────────┼─────────────────┤")
    print(f"│ Core Persona      │  {mean_core:>8.5f}  │  {min_core:>8.5f}  │  {max_core:>12.5f}   │")
    print(f"│ Idle Chat         │  {mean_idle:>8.5f}  │  {min_idle:>8.5f}  │  {max_idle:>12.5f}   │")
    print("├───────────────────┴─────────────┴─────────────┴─────────────────┤")
    print(f"│ Separation Ratio  : {ratio:>8.2f}×                                 │")
    print(f"│ Assertion 1 (m>0.1): {'✅ PASS' if mean_core > ASSERT_M_CORE_MIN else '❌ FAIL'}  "
          f"(mean_core={mean_core:.5f})                  │")
    print(f"│ Assertion 2 (≥5×): {'✅ PASS' if ratio >= ASSERT_RATIO_MIN else '❌ FAIL'}  "
          f"(ratio={ratio:.2f}×)                            │")
    print("└─────────────────────────────────────────────────────────────────┘")

    # ── Save Results ──────────────────────────────────────────────────────────
    results = {
        "axiom": PSYCHOLOGICAL_AXIOM,
        "model": evaluator_name,
        "core_persona": {
            "count":   len(core_scores),
            "mean_m":  mean_core,
            "min_m":   min_core,
            "max_m":   max_core,
            "scores":  core_scores,
            "reasons": core_reasons,
            "texts":   CORE_PERSONA_SENTENCES,
        },
        "idle_chat": {
            "count":   len(idle_scores),
            "mean_m":  mean_idle,
            "min_m":   min_idle,
            "max_m":   max_idle,
            "scores":  idle_scores,
            "reasons": idle_reasons,
            "texts":   IDLE_CHAT_SENTENCES,
        },
        "separation_ratio": ratio,
        "assertions": {
            "m_core_gt_01":   mean_core > ASSERT_M_CORE_MIN,
            "ratio_ge_5x":    ratio >= ASSERT_RATIO_MIN,
        },
    }
    out_path = OUT_DIR / "mass_separation.json"
    out_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nSaved: {out_path}")

    # ── Hard Assertions ───────────────────────────────────────────────────────
    failed = False

    if mean_core <= ASSERT_M_CORE_MIN:
        print()
        print("[CRITICAL FAILURE] ══════════════════════════════════════════════")
        print(f"  断言 1 失败: Core Persona mean(m) = {mean_core:.5f} ≤ {ASSERT_M_CORE_MIN}")
        print("  根本原因: 心理公理对当前模型没有足够的区分力。")
        print("  建议: 尝试更大模型（Qwen2.5-1.5B+）或调整公理措辞。")
        print("  ⛔ 停止后续所有脚本，等待统帅定夺！")
        print("═" * 60)
        failed = True

    if ratio < ASSERT_RATIO_MIN:
        print()
        print("[CRITICAL FAILURE] ══════════════════════════════════════════════")
        print(f"  断言 2 失败: 分离比 = {ratio:.2f}× < {ASSERT_RATIO_MIN}×")
        print(f"  (mean_core={mean_core:.5f}, mean_idle={mean_idle:.5f})")
        print("  根本原因: 闲聊语料 m 值与人设语料 m 值未能充分分离。")
        print("  ⛔ 停止后续所有脚本，等待统帅定夺！")
        print("═" * 60)
        failed = True

    if failed:
        sys.exit(1)

    print()
    print("✅ Phase 2 硬性断言 1 通过 — 核心人设质量成功分离！")
    print(f"   Core Persona mean(m) = {mean_core:.5f} > 0.1 ✓")
    print(f"   Separation Ratio     = {ratio:.2f}× ≥ 5× ✓")
    print()
    print("   → 继续 Phase 3: run_longitudinal_recall.py")
    print("=" * 70)


if __name__ == "__main__":
    main()
