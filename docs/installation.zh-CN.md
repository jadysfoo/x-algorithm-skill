# 安装与调用

从[GitHub](https://github.com/jadysfoo/x-algorithm-skill/archive/refs/heads/main.zip)下载 ZIP，解压后将外层项目目录改名为 `x-algorithm`。目录名称应为 `x-algorithm`，直接包含 `SKILL.md`、`references/` 和 `data/`。克隆源码时可用 `git clone https://github.com/jadysfoo/x-algorithm-skill.git x-algorithm` 保持目录名正确。使用技能只需宿主模型。

|平台|安装和调用|
|---|---|
|[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)|有 Skills 上传权限时，打开 Skills → Add → Upload from your computer，按导入提示操作。工作区没有入口或文件选择器不接受 ZIP 时，把 SKILL.md、data/algorithm-version.json 和这次任务用到的参考文件 附加到聊天，要求依据它审稿。|
|[Codex](https://developers.openai.com/codex/skills/)|解压到项目的 .agents/skills/x-algorithm/，在该项目打开 Codex，输入 $x-algorithm 或直接要求审稿。|
|[Meta Muse](https://www.meta.com/help/superintelligence/2797651547267109/)|消费者版官方帮助说明的是内置技能。第三方包安装尚未核实。可以在对话里提供单文件知识版的相关章节和草稿，要求按给定标准审稿；此文本方式未在该产品实机验证。|
|[Muse Code](https://dev.meta.ai/docs/muse-code/extending)|Meta 开发者 CLI 的安装方式已见官方文档。在解压目录的上一级运行 muse skills install ./x-algorithm --scope user，或将目录放入项目的 .agents/skills/。要求 Muse Code 用 x-algorithm 处理草稿。|
|[Claude Code](https://code.claude.com/docs/en/skills)|解压到项目的 .claude/skills/x-algorithm/，在项目会话中输入 /x-algorithm 加草稿，或直接描述任务。|
|[Cursor](https://cursor.com/docs/context/skills)|将目录放到项目的 .cursor/skills/x-algorithm/，打开 Agent 对话并点名使用。Cursor 文档入口目前跳转至 Agents Window 技能文档，其中明确列出了该路径。|
|[OpenClaw](https://docs.openclaw.ai/tools/skills)|放入工作区的 skills/x-algorithm/，在该工作区的新会话要求审稿。工作区允许列表可能影响加载。Git 或本地安装需手动替换或重装。|
|[Gemini CLI](https://geminicli.com/docs/cli/skills/)|在解压目录的上一级运行 gemini skills install ./x-algorithm，按提示确认。用 gemini skills list --all 查看，在允许技能的会话里要求审稿。|

例句：“使用 X Algorithm Skill 检查这条推文，保留我的表达风格。” 支持文件上传的环境可使用仓库内的 Markdown 文件。[ChatGPT 文件上传说明](https://help.openai.com/en/articles/8555545-uploading-files-audio-and-videos-to-chatgpt)

[GitHub Actions](https://github.com/jadysfoo/x-algorithm-skill/actions/workflows/algorithm-monitor.yml) 每天北京时间 13:19 巡检，也支持手动触发。仅自动接受可独立核验的点赞、回复、引用、复制链接、互关回复加权和网络外系数变化。逻辑改动和混合变更保留原知识并转入审核。主分支通过验证后，自动发布安装 ZIP、单文件 Markdown、knowledge.json 和校验值。

首次升级请从[最新发布页](https://github.com/jadysfoo/x-algorithm-skill/releases/latest)安装 1.1 或以上版本。所有写作模式都按内容匹配算法规则并复核成稿，快速模式仅隐藏分析。允许联网和运行 Python 的环境在调用时自动拉取知识，缓存 24 小时，存放于 ~/.cache/x-algorithm。仅支持联网读取的环境可在会话内加载。同步不向 GitHub 发送草稿。离线时使用最近有效版本。旧版及技能程序升级仍需重新安装，各平台能力有差异。
