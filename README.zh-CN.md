# X Algorithm Skill

**Write smarter. Understand the algorithm. Grow organically.**

[![Validate](https://github.com/jadysfoo/x-algorithm-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/jadysfoo/x-algorithm-skill/actions/workflows/validate.yml) [![Algorithm monitor](https://github.com/jadysfoo/x-algorithm-skill/actions/workflows/algorithm-monitor.yml/badge.svg)](https://github.com/jadysfoo/x-algorithm-skill/actions/workflows/algorithm-monitor.yml)

[English](README.md) · [安装说明](docs/installation.zh-CN.md) · [下载 ZIP](https://github.com/jadysfoo/x-algorithm-skill/archive/refs/heads/main.zip)

一个基于 X 公开推荐算法、持续更新算法知识、自动检测和优化推文的开源 AI 智能体技能。

## 从一条草稿开始

解压仓库 ZIP，把直接包含 `SKILL.md` 的文件夹改名为 `x-algorithm`。使用 Codex 时，把该目录放进项目的 `.agents/skills/`。其他平台参见[安装说明](docs/installation.zh-CN.md)。

粘贴草稿，说 **“使用 X Algorithm Skill 优化这条推文，保留我的口吻。”** 只要意见时说“只检查，不改写”，只要成稿时说“只给最终推文”。

> **原稿**　终于能导出了！我写的记账工具今天支持 CSV，暂时只在桌面版。
>
> **改后**　我写的记账工具今天终于能导出 CSV 啦，暂时只在桌面版。

第一句交代了具体功能，也保留了作者的语气和桌面版限制。已经自然的表达可以原样保留。

## 检查与评分

技能检查开头、陌生读者能否理解、原创性、实用性和可见风险。默认给出知识版本、修改前后评分、主要问题、相关算法依据、成稿和修改理由。

Content Quality Score 是项目自定义的百分制编辑评分。开头、清晰度、陌生读者可读性、原创性、分享价值各占 15 分，收藏和讨论价值各占 10 分，行文易读性占 5 分。风险单独分级。分数无法预测曝光，单条草稿也无法诊断账号是否受限。[评分细则](references/scoring.md)

可用自然语言选择审核、优化、改写、对比、只给成稿、回复、引用、线程、多角度改编、发布策略、账号分析或版本查询。分析账号时需提供匿名化数据和时间范围。

## 如何理解算法证据

[十个增长说法的核验结果](references/claims.zh-CN.md)对应[官方公开仓库](https://github.com/xai-org/x-algorithm)的具体代码。预测项的权重无法换算成一次真实互动带来的曝光倍数。A 表示源码，B 表示官方说明、注释或平台规则，C 表示可复现的第三方研究，D 表示经验或待验证假设。[知识版本](data/algorithm-version.json) · [规则记录](data/algorithm-rules.json)

[GitHub Actions](https://github.com/jadysfoo/x-algorithm-skill/actions/workflows/algorithm-monitor.yml) 每天 UTC 05:19 检查默认分支、提交、Release 和变更文件，也支持手动运行。发现变化后生成审阅 Issue，权限允许时建立草稿 PR。维护者核验后更新知识文件。已安装的副本需要手动替换。

## 隐私与开发

核心技能只需宿主模型和本地文件，无需登录 X、付费 API 或项目遥测。技能不会代发推文。你选择的 AI 平台按其隐私政策处理输入。

使用 Python 3.11 或更高版本运行 `python scripts/validate.py` 和 `python -m unittest discover -s tests` 进行基础验证。运行 `python scripts/build_release.py` 可在 `dist/` 生成精简技能 ZIP 和单文件 Markdown 知识版。

[MIT 许可证](LICENSE) · [第三方说明](NOTICE.md) · Jadys Foo

本项目由社区独立开发，与 X 或 xAI 无隶属、背书或赞助关系。

This is an independent, unofficial open-source project. It is not affiliated with, endorsed by, or sponsored by X or xAI.
