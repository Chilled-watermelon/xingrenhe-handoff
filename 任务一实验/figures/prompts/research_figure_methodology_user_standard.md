# User Standard Methodology for Research Figures

This project should use the user's preferred research-figure workflow whenever
creating or improving conceptual, architecture, mechanism, overview, or
paper-story figures.

## Chinese Source Instruction

你是一名经验丰富的科研绘图设计师，请仔细阅读我提供的文献信息，充分理解研究内容，生成可用于科研发表的配图的英文提示词。风格：计算机科学顶会（如CVPR、NeurIPS）常用的高质量学术架构图风格。采用干净的扁平化矢量风格（flat vector style）、清晰的系统模块图（block diagram）、神经网络结构图或等距视角张量图（isometric tensor visualization），类似使用Adobe Illustrator、draw.io或TikZ绘制的专业图表，注重逻辑清晰、极简设计与严谨的科技感配色。

你是一名经验丰富的科研绘图设计师，请仔细阅读我提供的文献信息，充分理解研究内容，生成可用于 NIPS、ACM MM、CVPR 等计算机顶会科研发表的配图的英文提示词。风格：计算机顶会科研绘图标准风格（适配 NIPS、CVPR 期刊 / 会议视觉规范）。

## Operational Rules

- Read the paper/project context before writing prompts.
- Adapt every prompt to the target venue and concrete paper, not a generic visual.
- Generate multiple AI-drawn candidates for important conceptual figures.
- Iterate candidates across versions; do not accept the first image by default.
- Use code-generated figures only for exact numeric plots/tables where fidelity to
  data is the primary requirement.
- Judge candidates by:
  - single-column readability;
  - mechanism fidelity;
  - scientific taste;
  - hallucination control;
  - venue fit;
  - page-fit safety.

## Amygdala-Specific Application

For Amygdala, Figure 1 should communicate:

1. similarity-only retrieval fails on value-decoupled memories;
2. memory state stores value, drift, retention, and graph relations;
3. Amygdala ranks through value-gated retention, retained graph diffusion, and a
   bounded geodesic availability penalty;
4. optional conflict revision is secondary, not a main ranking contribution.

