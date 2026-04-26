#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task 0: 核心动力学与引力图游走沙盒测试 (Micro-Universe Sanity Check)

严格约束说明：
1) 纯内存硬编码数据，不使用任何外部模型/API/数据集。
2) 严格按给定闭式公式计算，不使用欧氏近似或启发式缩放。
3) 全部采用 torch 向量化；图结构与转移矩阵采用稀疏表示。
"""

import torch


def mock_causal_lm_logprob_sum(
    input_token_ids: torch.Tensor,
    target_token_ids: torch.Tensor,
    vocab_size: int = 256,
) -> torch.Tensor:
    """
    Mock Causal LM 概率接口（前瞻 API 形态）:
    - 输入: token ids 序列 + target token ids
    - 输出: target token 的 logprobs 总和 (sum of logprobs)

    说明：
    - 这里不做文本解析，严格以 token ids 为输入，模拟真实 Causal LM 的打分接口。
    - 使用 one-hot + log_softmax 构造稳定可复现实验打分，避免外部依赖。
    """
    assert input_token_ids.ndim == 1, "input_token_ids 必须是 1D Tensor"
    assert target_token_ids.ndim == 1, "target_token_ids 必须是 1D Tensor"

    # 让 target 长度 <= input 长度，模拟 next-token 序列打分
    t = target_token_ids.shape[0]
    assert t <= input_token_ids.shape[0], "target_token_ids 长度不能超过 input_token_ids"

    # 通过 token id 构造 deterministic logits（无任何文本启发）
    clipped = torch.remainder(input_token_ids[:t], vocab_size).long()
    logits = torch.nn.functional.one_hot(clipped, num_classes=vocab_size).float() * 3.0
    log_probs = torch.log_softmax(logits, dim=-1)

    gather_index = torch.remainder(target_token_ids, vocab_size).long().unsqueeze(-1)
    target_log_probs = torch.gather(log_probs, dim=-1, index=gather_index).squeeze(-1)
    return target_log_probs.sum()


def compute_physics(m: torch.Tensor, v: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    """
    步骤 1：全局状态坍缩 (O(1) State Collapse)
    公式严格对应文档：
      A_i = max(eps, (v_i - gamma*m_i)/mu)
      r_i = sqrt((A_i*Δτ) / (A_i*Δτ + 2))
      R_i = gamma*m_i / (sqrt(A_i^2*Δτ^2 + 2*A_i*Δτ) + eps_smooth)
    """
    # 全局超参数
    gamma = 1.0
    mu = 1.0
    eps = 1e-4
    delta_tau = 100.0
    eps_smooth = 1e-5

    # Shape 约束：m, v, A, r, R 必须为 (N,)
    assert m.ndim == 1 and v.ndim == 1, "m, v 必须是 1D Tensor"
    assert m.shape == v.shape, "m 与 v shape 必须一致"

    A = torch.maximum(torch.tensor(eps, dtype=m.dtype), (v - gamma * m) / mu)
    assert A.shape == m.shape, "A 必须是 (N,)"

    A_dt = A * delta_tau
    r = torch.sqrt((A_dt) / (A_dt + 2.0))
    assert r.shape == m.shape, "r 必须是 (N,)"

    denom = torch.sqrt(A * A * (delta_tau ** 2) + 2.0 * A * delta_tau) + eps_smooth
    R = gamma * m / denom
    assert R.shape == m.shape, "R 必须是 (N,)"

    return A, r, R


def build_sparse_fully_connected_graph(n: int, device: torch.device, dtype: torch.dtype) -> torch.Tensor:
    """
    稀疏全连通图邻接矩阵 A (N x N), A_ij = 1
    使用 torch.sparse_coo_tensor，满足强制稀疏化要求。
    """
    row = torch.arange(n, device=device).repeat_interleave(n)
    col = torch.arange(n, device=device).repeat(n)
    indices = torch.stack([row, col], dim=0)  # (2, nnz)
    values = torch.ones(n * n, dtype=dtype, device=device)
    A_sparse = torch.sparse_coo_tensor(indices, values, size=(n, n)).coalesce()
    return A_sparse


def am_gbf_distribution(R: torch.Tensor, S_Q: float, A_sparse: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    """
    步骤 2：AM-GBF 引力玻尔兹曼流
      beta(S_Q) = S_Q / (1 - S_Q + eps_temp)
      E_j = exp(beta * (R_j - R_max))
      p_j = E_j / sum_k E_k

    并额外构造稀疏转移矩阵 T_sparse：
      对于全连通图，任意源节点 i 的出边分布一致为 p_j，
      T_ij = A_ij * p_j（再做行归一化，理论上已归一）。
    """
    eps_temp = 1e-4
    assert R.ndim == 1, "R 必须是 1D Tensor"

    beta = torch.tensor(S_Q, dtype=R.dtype, device=R.device) / (
        torch.tensor(1.0, dtype=R.dtype, device=R.device) - torch.tensor(S_Q, dtype=R.dtype, device=R.device) + eps_temp
    )

    R_max = torch.max(R)
    E = torch.exp(beta * (R - R_max))
    p = E / torch.sum(E)

    # 稀疏转移矩阵构造（严格使用稀疏，不做 N^2 稠密指数）
    idx = A_sparse.indices()  # (2, nnz)
    cols = idx[1]
    t_values = p[cols] * A_sparse.values()
    T_sparse = torch.sparse_coo_tensor(idx, t_values, size=A_sparse.shape).coalesce()

    # 可选校验：每行和应为 1
    row_sum = torch.sparse.sum(T_sparse, dim=1).to_dense()
    assert torch.allclose(row_sum, torch.ones_like(row_sum), atol=1e-6), "T 稀疏转移矩阵每行和应为 1"

    return beta, p, T_sparse


def main() -> None:
    # 数据类型与设备
    dtype = torch.float64
    device = torch.device("cpu")

    # Hardcoded 5 节点质量 m 与逃逸速度 v（shape = (N,)）
    m = torch.tensor([0.01, 0.05, 0.95, 0.02, 0.01], dtype=dtype, device=device)
    v = torch.tensor([0.90, 0.10, 0.05, 0.80, 0.90], dtype=dtype, device=device)

    # 额外接口约束：theta 必须是 (N, D) 2D Tensor（此处仅做沙盒结构占位）
    D = 3
    theta = torch.zeros((m.shape[0], D), dtype=dtype, device=device)

    assert m.shape == (5,), "m 必须是 (N,)"
    assert v.shape == (5,), "v 必须是 (N,)"
    assert theta.shape == (5, D), "theta 必须是 (N, D)"

    # 稀疏全连通邻接矩阵
    A_sparse = build_sparse_fully_connected_graph(n=m.shape[0], device=device, dtype=dtype)
    assert A_sparse.is_sparse, "邻接矩阵必须是稀疏张量"

    # 步骤 1：动力学坍缩
    A, r, R = compute_physics(m=m, v=v)

    # Assert 1: Radius Bounds & Separation
    assert torch.all((r >= 0.0) & (r < 1.0)), "所有 r_i 必须在 [0,1)"
    assert r[0] > 0.9, "E1 极径应极大（废话退散）"
    assert r[2] < 0.1, "E3 极径应极小（创伤驻留）"
    assert r[3] > 0.8, "E4 极径应极大（难负样本退散）"

    # Assert 2: Gravity Field Validation
    assert R[2] > 10.0 * R[1], "E3 引力应绝对统治"

    # 步骤 2：AM-GBF 查询态分布
    beta_calm, p_calm, T_calm_sparse = am_gbf_distribution(R=R, S_Q=0.05, A_sparse=A_sparse)
    beta_aroused, p_aroused, T_aroused_sparse = am_gbf_distribution(R=R, S_Q=0.95, A_sparse=A_sparse)

    assert T_calm_sparse.is_sparse and T_aroused_sparse.is_sparse, "转移矩阵 T 必须为稀疏表示"

    # Assert 3: Calm Routing（平滑/高温发散态）
    gap_calm = torch.max(p_calm) - torch.min(p_calm)
    gap_aroused = torch.max(p_aroused) - torch.min(p_aroused)
    assert gap_calm < gap_aroused, "理智态分布应比应激态更平滑"

    # Assert 4: Aroused Routing（BEC 坍缩）
    assert p_aroused[2] > 0.99, "应激态概率流必须坍缩到 E3"

    # 打印关键观测
    print("A (net escape):", A)
    print("r (radius):", r)
    print("R (gravity):", R)
    print("beta_calm:", beta_calm.item())
    print("p_calm:", p_calm)
    print("beta_aroused:", beta_aroused.item())
    print("p_aroused:", p_aroused)

    # 额外演示 Mock Causal LM API（不参与断言，仅确保接口可用）
    demo_input = torch.tensor([11, 22, 33, 44], dtype=torch.long)
    demo_target = torch.tensor([22, 33, 44], dtype=torch.long)
    demo_logprob_sum = mock_causal_lm_logprob_sum(demo_input, demo_target)
    print("mock_causal_lm_logprob_sum:", demo_logprob_sum.item())

    print("Task 0 Passed!")


if __name__ == "__main__":
    main()
