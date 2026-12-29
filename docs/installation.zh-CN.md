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

升级时下载更新后的仓库 ZIP，替换本地目录或重新导入；使用平台安装器的，依照该平台方式重装。开启新会话，用 algorithm-update 检查版本。知识文件需要重新附加。仓库每日巡检与个人安装的更新各自独立。以上路径依据平台文档，尚未逐个平台实机验证。
