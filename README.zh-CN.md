# X Algorithm Skill

**Write smarter. Understand the algorithm. Grow organically.**

[![Validate](https://github.com/jadysfoo/x-algorithm-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/jadysfoo/x-algorithm-skill/actions/workflows/validate.yml) [![Algorithm monitor](https://github.com/jadysfoo/x-algorithm-skill/actions/workflows/algorithm-monitor.yml/badge.svg)](https://github.com/jadysfoo/x-algorithm-skill/actions/workflows/algorithm-monitor.yml)

[English](README.md) · [安装说明](docs/installation.zh-CN.md) · [下载 ZIP](https://github.com/jadysfoo/x-algorithm-skill/archive/refs/heads/main.zip)

一个基于 X 公开推荐算法、持续更新算法知识、自动检测和优化推文的开源 AI 智能体技能。

## 安装到你的 AI 助手

[＋ Add to Muse](https://jadysfoo.github.io/x-algorithm-skill/?lang=zh#muse) · [＋ Add to ChatGPT](https://jadysfoo.github.io/x-algorithm-skill/?lang=zh#chatgpt) · [＋ Install in Codex](https://jadysfoo.github.io/x-algorithm-skill/?lang=zh#codex) · [＋ Install in Claude Code](https://jadysfoo.github.io/x-algorithm-skill/?lang=zh#claude) · [↓ Download Skill](https://jadysfoo.github.io/x-algorithm-skill/?lang=zh#other)

**Muse 空间** · 将下方指令复制到 Muse 新对话。若无法联网读取，请直接粘贴[完整的 28 项创建指令](muse/SPACE.zh-CN.md)。每位用户自行创建私人空间，功能取决于账号权限。

```text
请为我创建一个私人的 Muse 空间「X Algorithm Studio」。读取下面的完整创建指令并在空间内实际搭建，已有同名空间时保留草稿和个人设置。
https://raw.githubusercontent.com/jadysfoo/x-algorithm-skill/main/muse/SPACE.zh-CN.md

请加载 X Algorithm Skill，配置推文检测、优化、版本对比、跳转 X 和每日知识检查。仅在我点击发布按钮后打开 X，由我确认发送。无法读取文件时请告诉我粘贴完整版。完成后列出真实可用的功能和限制。
```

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

[GitHub Actions](https://github.com/jadysfoo/x-algorithm-skill/actions/workflows/algorithm-monitor.yml) 每天北京时间 13:19 巡检，也支持手动触发。仅自动接受可独立核验的点赞、回复、引用、复制链接、互关回复加权和网络外系数变化。逻辑改动和混合变更保留原知识并转入审核。主分支通过验证后，自动发布安装 ZIP、单文件 Markdown、knowledge.json 和校验值。

首次升级请从[最新发布页](https://github.com/jadysfoo/x-algorithm-skill/releases/latest)安装 1.1 或以上版本。所有写作模式都按内容匹配算法规则并复核成稿，快速模式仅隐藏分析。允许联网和运行 Python 的环境在调用时自动拉取知识，缓存 24 小时，存放于 ~/.cache/x-algorithm。仅支持联网读取的环境可在会话内加载。同步不向 GitHub 发送草稿。离线时使用最近有效版本。旧版及技能程序升级仍需重新安装，各平台能力有差异。

## 隐私与开发

核心技能只需宿主模型和本地文件，无需登录 X、付费 API 或项目遥测。技能不会代发推文。你选择的 AI 平台按其隐私政策处理输入。

使用 Python 3.11 或更高版本运行 `python scripts/validate.py` 和 `python -m unittest discover -s tests` 进行基础验证。运行 `python scripts/build_release.py` 可在 `dist/` 生成精简技能 ZIP 和单文件 Markdown 知识版。

[MIT 许可证](LICENSE) · [第三方说明](NOTICE.md) · Jadys Foo

本项目由社区独立开发，与 X 或 xAI 无隶属、背书或赞助关系。

This is an independent, unofficial open-source project. It is not affiliated with, endorsed by, or sponsored by X or xAI.
