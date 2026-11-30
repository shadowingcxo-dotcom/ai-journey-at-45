# AI Journey at 45 — Road to OpenAI

《45岁学AI》重启版从 2026-11-27 开始。职业目标于 2026-11-30 更新，重点加入技术支持和企业业务系统分析，继续培养 OpenAI 企业内部应用、全栈和 AI 应用开发能力，并以 Anthropic Software Engineer, Business Technology 作为相关岗位参照。内部编号用 R2-EP001 至 R2-EP100，公开视频标题使用新版英文系列名加 EP 编号。

## 从哪里开始

[100集课程目录](ROADMAP.md) · [进度与作品登记](PROGRESS.md) · [EP001 动手课](episodes/ep001/README.md) · [下一集 EP002](ROADMAP.md#下一集-ep002)

主线项目是企业工单与业务审批工作台，覆盖客户报障、分派、诊断、升级、恢复和审批，也加入带人工确认的 AI 建议。第二个项目是独立的自助故障诊断与知识库，再把两个项目确实共用的接口抽成共享能力。企业案例可以取材于真实 IT 项目、企业运营和 OutSystems 工作流。公开材料使用合成数据和匿名化流程，并注明模拟场景、AI 协助及本人完成的部分。

## 招聘要求如何落实

| 岗位及职责依据 | 需要练习的工作 | 应能展示的证据 |
|---|---|---|
| Technical Support Specialist / Engineer · [NOC 22221 职责参照](https://noc.esdc.gc.ca/Structure/NOCProfile?GocTemplateCulture=en-CA&code=22221&version=2021.0) | 分诊工单、复现故障，用 SQL、API、日志和网络证据缩小范围，沟通影响并验证修复 | 英文客户更新、升级交接、事件报告、复现脚本和知识库条目 |
| Business Systems Analyst / Specialist · [NOC 21221 职责参照](https://noc.esdc.gc.ca/Structure/NOCProfile?GocTemplateCulture=en-CA&code=21221&version=2021.0) | 访谈并记录需求，建模业务流程、设计系统集成并组织用户验收 | 英文现状与目标流程、需求和验收矩阵、集成设计与 UAT 结果 |
| [OpenAI · Full Stack Software Engineer, Sales Platform](https://openai.com/careers/full-stack-software-engineer-sales-platform-san-francisco/) | 构建内部 Web 应用、集成和共享平台能力，处理敏感信息、数据完整性与可靠性 | 一条前后端贯通的真实流程、权限测试、失败恢复记录、架构取舍 |
| [OpenAI · Capacity Systems Software Engineer](https://openai.com/careers/capacity-systems-software-engineer-san-francisco/) | 将跨部门表格流程变成可靠的软件，与实际使用者核对需求 | 流程图、用户验收、性能或时间指标与可复现实测 |
| [Anthropic · Software Engineer, Business Technology](https://job-boards.greenhouse.io/anthropic/jobs/5400153008) | 用 Python、TypeScript、React 端到端交付内部产品，理解使用者需求并验证效果 | 从访谈到原型、部署、反馈、迭代的案例，以及本人可以现场解释和修改的实现 |

课程产出可作为应聘证据。NOC 分类依据实际职责，同一个岗位名称可能对应不同类别。到 EP100 逐项评价能力、经验与缺口，并复核招聘要求。

## 每集工作方式

1. 先说明一个用户问题、一个可观察的成功条件。学习者先预测并动手；遇到阻碍时，导师依次给定位问题、线索、局部示例。
2. 在 episodes/epNNN/ 保存英文 notes.md 和相关源码，跨集复用的源码可用相对路径及 Git 提交定位。笔记写预测、实际结果、调试过程、本人工作与 AI 协助。测试集也保留对应测试代码或重现案例。
3. 学习者亲自运行、观察、解释，再独立完成一个小变式。将证据、作品和下一步填入进度表。完成课程准备、录完视频和掌握技能分别登记。
4. 每十集做一次陌生任务：独立实现、复现并修复一个问题、解释一个设计选择；每项记“独立完成 / 提示后完成 / 待补”。写英文复盘，记录最薄弱项和重测任务。只有独立演示后才记为掌握。
5. GitHub 作品集仅从本独立仓库发布。提交前查看暂存差异与 Git 作者邮箱，使用公开身份或 GitHub noreply 邮箱。API 密钥通过环境变量注入；使用合成资料，检查日志、测试夹具、截图与 Git 历史。OBS 只捕获课程窗口，录后查画面、声音、通知和身份信息，发现泄露先撤换素材；实际外泄的密钥立即轮换。
6. 新版 GitHub 远端和 YouTube 系列入口在进度页登记，发布成功后补公开链接。上传核对新版系列名、集数、哈希及已有视频，旧版上传队列独立运行。

## 旧成果索引

旧版路线 AI-Learning-100-Episode-Roadmap.md 与 state.json 保存在原 youtube-ai-series 本地档案；NextWordLab（model.py、server.py、index.html）和 TinyTransformer（predict.py）保存在原 Documents/Codex 目录。可用作已有作品与能力参照。新版从零登记学习证据。
