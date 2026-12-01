# Stanford CS329Z · Engineering AI Agents · Fall 2026

From 45 的长期共同参考，适用于 AI & Software Development 与 Robotics Exploration。以下按 2026 年 12 月 1 日核对到的官网公开链接编排。日期沿用 Stanford 课表。讲义以官网提供的 PDF 链接为准。官网可能在之后补上录像和讲义。

[课程官网与完整课表](https://cs329z.stanford.edu/) · [课程说明、先修要求及项目安排](https://cs329z.stanford.edu/logistics.html)

- 来源及讲师：Stanford University · Diyi Yang、Michael Ryan、John Yang。
- 学习状态：已索引，待按需学习。
- 对应课程或实验：参见下表。机器人应用为后续可选参考。
- 个人学习笔记：待实际查阅或实践后记录。

课程从 compound AI systems 出发，先构建 RAG、tool use 和 agent loop 等基本组件，再学习 orchestration、数据、评估和安全。Stanford 的正式课程含两份编程作业、论文短讲和季度项目。在 From 45 中按问题查阅，需要时再把整门课设成独立路线。

## 两条路线怎么用

| 遇到的主题 | AI & Software Development | Robotics Exploration |
|---|---|---|
| Agent Architecture、Context Engineering、RAG | 企业工单、知识库及 agent loop；区分检索质量、上下文组织和生成结果 | 把任务、传感器状态摘要及说明书放进合适的上下文；阅读 9 月 23、28、30 日和 10 月 12 日 |
| MCP、Tool Use、Safety | EP053–060 可查循环终止、工具边界、超时、人工确认及审计 | 从只读状态查询开始理解 tool schema，区分建议、获准操作与真实执行；阅读 10 月 5 日和 11 月 18 日 |
| Memory、Personal Agents | 区分当前对话、长期偏好、历史记录与可复用步骤 | 对照语言陪练和陪伴原型，讨论保存什么、如何删除、何时才主动发起对话；阅读 10 月 14 日和 12 月 2 日 |
| Multi-Agent Systems、Evaluation | 学会根据单 Agent 基线比较分工价值，用记录复现失败 | 在仿真或现有设备上先定义成功、超时和终止条件，再比较单 Agent 与多 Agent 的开销；阅读 10 月 19 日、11 月 4 日和 11 日 |

## 编程作业、课堂代码与项目

| 材料 | 官方链接 | 可参考的内容 |
|---|---|---|
| HW1 · Building an Agent Harness | [作业说明 PDF](https://github.com/cs329z/assignment1-harness/blob/main/cs329z_assignment1_harness.pdf) · [Starter repository](https://github.com/cs329z/assignment1-harness) | 从邮件检索和推理流水线扩展到 tools、memory、agent loop 与人工确认 |
| HW2 · Building an Evaluation Task | [作业说明 PDF](https://github.com/cs329z/assignment2-evals/blob/main/cs329z_assignment2_evaluation.pdf) · [Starter repository](https://github.com/cs329z/assignment2-evals) | 设计 evaluation task、grader 和停止条件，分析 agent 的错误 |
| Frameworks & Orchestration · Lecture 5 | [Notebook](https://github.com/cs329z/lecture5-frameworks/blob/main/lecture5.ipynb) · [示例仓库](https://github.com/cs329z/lecture5-frameworks) | DSPy、LangGraph、Temporal 与示例日历工具 |
| 论文短讲与季度项目 | [Paper Video handout](https://web.stanford.edu/class/cs329z/assignments/paper_video.pdf) · [项目和考核说明](https://cs329z.stanford.edu/logistics.html#coursework) | 参考 Stanford 的论文讲解要求和项目阶段安排 |

## 课程大纲、讲义和视频

官网这次列有 19 次讲授或对谈、15 份 PDF 讲义、16 个公开视频链接。11 月 23 日、25 日为假期。Logistics 另列课程 Canvas 作为校内录像入口。

| 课程日期 | 主题 | 可查的问题 | 官方讲义、视频及课堂代码 |
|---|---|---|---|
| Sep 23 | Agent Architecture | 从模型、工具、状态与环境理解 workflow 和 agent loop 的基本区别。 | [讲义 PDF](https://web.stanford.edu/class/cs329z/slides/lecture01.pdf) · [视频](https://youtu.be/DGI4vucR71w) |
| Sep 28 | Context Engineering | 看上下文窗口、结构化输出和推理设置怎样影响系统。 | [讲义 PDF](https://web.stanford.edu/class/cs329z/slides/lecture02.pdf) · [视频](https://youtu.be/Vr1NzH8bT44) |
| Sep 30 | RAG | 把切分、索引、检索、重排和生成拆开排查。 | [讲义 PDF](https://web.stanford.edu/class/cs329z/slides/lecture03.pdf) · [视频](https://youtu.be/psLc-46GqY0) |
| Oct 5 | Tool Use / MCP | 比较 REST、function calling 与 MCP 的职责，并检查工具调用结果。 | [讲义 PDF](https://web.stanford.edu/class/cs329z/slides/lecture04.pdf) · [视频](https://youtu.be/s0S38lz6O7M) |
| Oct 7 | Frameworks & Orchestration | 观察 DSPy、LangGraph 和 Temporal 如何组织有状态的任务。 | [讲义 PDF](https://web.stanford.edu/class/cs329z/slides/lecture05.pdf) · [视频](https://youtu.be/q0Q-Hy8TTps) · [代码](https://github.com/cs329z/lecture5-frameworks) |
| Oct 12 | Agent Design Patterns | 用 ReAct、上下文压缩和隔离比较不同控制流程。 | [讲义 PDF](https://web.stanford.edu/class/cs329z/slides/lecture06.pdf) · [视频](https://youtu.be/JC_pLC5EX_w) |
| Oct 14 | Memory | 区分 working、episodic、semantic 和 procedural memory，考虑维护与遗忘。 | [讲义 PDF](https://web.stanford.edu/class/cs329z/slides/lecture07.pdf) · [视频](https://youtu.be/qh5tP6PBZ6U) |
| Oct 19 | Multi-Agent Systems | 判断什么时候需要分工，怎样处理 handoff、共享状态和协调成本。 | [讲义 PDF](https://web.stanford.edu/class/cs329z/slides/lecture08.pdf) · [视频](https://youtu.be/TlX_ft_PQIM) |
| Oct 21 | Optimization | 区分上下文优化和模型权重优化，衡量收益与代价。 | [讲义 PDF](https://web.stanford.edu/class/cs329z/slides/lecture09.pdf) · [视频](https://youtu.be/e_m99aR7_3Q) |
| Oct 26 | Terminal-Bench | 看终端任务怎样用环境和可执行的评分来判断完成情况。 | [讲义 PDF](https://web.stanford.edu/class/cs329z/slides/lecture10.pdf) · [视频](https://youtu.be/7GW-9ug2nvw) |
| Oct 28 | Agent Data | 区分 trajectories、示范与反馈，分开优化数据和评估数据。 | [讲义 PDF](https://web.stanford.edu/class/cs329z/slides/lecture11.pdf) · [视频](https://youtu.be/HbgZFwWj4vY) |
| Nov 2 | Data Quality | 从任务轨迹选出有代表性的样本并检查标注质量。 | [讲义 PDF](https://web.stanford.edu/class/cs329z/slides/lecture12.pdf) · [视频](https://youtu.be/y2cwbmOy12U) |
| Nov 4 | Evaluation | 把评估写成 request、environment、stopping criteria 和 scorer。 | [讲义 PDF](https://web.stanford.edu/class/cs329z/slides/lecture13.pdf) · [视频](https://youtu.be/_iVIugwpiUI) |
| Nov 9 | Andrew Ng 对谈 | 课程公开对谈。 | [视频](https://youtu.be/aDHf1r6ZZRA) · 无讲义链接 |
| Nov 11 | LLM-as-Judge | 比较自动评分、模型评分和人工评价，并记录可重复性。 | [讲义 PDF](https://web.stanford.edu/class/cs329z/slides/lecture15.pdf) · [视频](https://youtu.be/J61-q-mk9y0) |
| Nov 16 | SWE-bench | 理解基于真实软件问题的评测及其与工具环境的关系。 | [视频](https://youtu.be/heiGKFgvJvk) · 无讲义链接 |
| Nov 18 | Safety | 关注工具权限、隐私、外部内容注入和 human-in-the-loop 批准。 | [讲义 PDF](https://web.stanford.edu/class/cs329z/slides/lecture17.pdf) · 无公开视频链接 |
| Nov 30 | Coding Agents | 从软件开发案例理解 harness、工作环境和评估的配合。 | 无讲义链接 · 无公开视频链接 |
| Dec 2 | Personal Agents | 讨论 personalization、mixed initiative，以及什么时候应主动提醒或等待。 | 无讲义链接 · 无公开视频链接 |
| Dec 9 | Final Project Demo Day | 项目展示 | 官网未列讲义或录像 |

## 论文与课程阅读

| 讲次 | 主要阅读 | 补充阅读 |
|---|---|---|
| Sep 23 · Agent Architecture | [The Shift from Models to Compound AI Systems](https://bair.berkeley.edu/blog/2024/02/18/compound-ai-systems/) · [LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/) · [AI Agents That Matter](https://arxiv.org/abs/2407.01502) | — |
| Sep 28 · Context Engineering | [Attention Is All You Need](https://arxiv.org/abs/1706.03762) · [Transformers are RNNs: Fast Autoregressive Transformers with Linear Attention](https://arxiv.org/abs/2006.16236) · [Effective Context Engineering for AI Agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | — |
| Sep 30 · RAG | [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) · [Dense Passage Retrieval for Open-Domain Question Answering](https://arxiv.org/abs/2004.04906) · [ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT](https://arxiv.org/abs/2004.12832) | — |
| Oct 5 · Tool Use / MCP | [Toolformer: Language Models Can Teach Themselves to Use Tools](https://arxiv.org/abs/2302.04761) · [Gorilla: Large Language Model Connected with Massive APIs](https://arxiv.org/abs/2305.15334) · [Model Context Protocol Specification, revision 2025-06-18. modelcontextprotocol.io (2025).](https://modelcontextprotocol.io/specification/2025-06-18) | — |
| Oct 7 · Frameworks & Orchestration | [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714) · [LangGraph Overview](https://docs.langchain.com/oss/python/langgraph/overview) · [HarnessTax: How Much Does the Harness Matter for Coding Agents?](https://arena.ai/blog/coding-agents-harness-tax) | — |
| Oct 12 · Agent Design Patterns | [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) · [Building Effective AI Agents](https://www.anthropic.com/engineering/building-effective-agents) · [Context Engineering](https://www.langchain.com/blog/context-engineering-for-agents) | [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) · [Executable Code Actions Elicit Better LLM Agents](https://arxiv.org/abs/2402.01030) |
| Oct 14 · Memory | [Cognitive Architectures for Language Agents](https://arxiv.org/abs/2309.02427) · [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) · [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) | — |
| Oct 19 · Multi-Agent Systems | [AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation](https://arxiv.org/abs/2308.08155) · [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296) | — |
| Oct 21 · Optimization | [GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning](https://arxiv.org/abs/2507.19457) · [Optimizing Instructions and Demonstrations for Multi-Stage Language Model Programs](https://arxiv.org/abs/2406.11695) · [DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models](https://arxiv.org/abs/2402.03300) | — |
| Oct 26 · Terminal-Bench | [Terminal-Bench project site (leaderboard, tasks, and harness).](https://www.tbench.ai/) · [Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces](https://arxiv.org/abs/2601.11868) | — |
| Oct 28 · Agent Data | [Data Flywheels for LLM Applications](https://www.sh-reya.com/blog/ai-engineering-flywheel/) | [Large Language Models for Data Annotation and Synthesis: A Survey](https://aclanthology.org/2024.emnlp-main.54/) |
| Nov 2 · Data Quality | [SWE-smith: Scaling Data for Software Engineering Agents](https://arxiv.org/abs/2504.21798) · [Who Validates the Validators? Aligning LLM-Assisted Evaluation with Human Preferences](https://arxiv.org/abs/2404.12272) | [LIMA: Less Is More for Alignment](https://arxiv.org/abs/2305.11206) |
| Nov 4 · Evaluation | [Establishing Best Practices for Building Rigorous Agentic Benchmarks](https://arxiv.org/abs/2507.02825) | [How to Build Good Language Modeling Benchmarks](https://ofir.io/How-to-Build-Good-Language-Modeling-Benchmarks/) · [tinyBenchmarks: Evaluating LLMs with Fewer Examples](https://arxiv.org/abs/2402.14992) |
| Nov 11 · LLM-as-Judge | [Demystifying Evals for AI Agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) · [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685) · [AutoMetrics: Approximate Human Judgements with Automatically Generated Evaluators](https://arxiv.org/abs/2512.17267) | [AutoLibra: Agent Metric Induction from Open-Ended Human Feedback](https://openreview.net/forum?id=4BjGVZ7Bxn) |
| Nov 16 · SWE-bench | [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://arxiv.org/abs/2310.06770) | — |
| Nov 18 · Safety | [PrivacyLens: Evaluating Privacy Norm Awareness of LMs in Action](https://arxiv.org/abs/2409.00138) · [Searching for Privacy Risks in LLM Agents via Simulation](https://arxiv.org/abs/2508.10880) · [Agentic LLMs as Powerful Deanonymizers](https://arxiv.org/abs/2601.05918) | [Contextualized Privacy Defense for LLM Agents](https://arxiv.org/abs/2603.02983) · [Understanding Prompt Injections: A Frontier Security Challenge](https://openai.com/index/prompt-injections/) · [Anthropic's Responsible Scaling Policy](https://www.anthropic.com/news/anthropics-responsible-scaling-policy) |
| Nov 30 · Coding Agents | [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793) · [OpenHands: An Open Platform for AI Software Developers](https://arxiv.org/abs/2407.16741) | [Claude Code: Best Practices for Agentic Coding](https://www.anthropic.com/engineering/claude-code-best-practices) · [Effective Harnesses for Long-Running Agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) |
| Dec 2 · Personal Agents | [Creating General User Models from Computer Use](https://arxiv.org/abs/2505.10831) | [Learning Next Action Predictors from Human-Computer Interaction](https://arxiv.org/abs/2603.05923) · [OpenClaw: Open-source proactive AI agent](https://github.com/openclaw/openclaw) |
