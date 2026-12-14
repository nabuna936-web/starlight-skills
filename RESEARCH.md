# 公开热度调研与能力差异

核实日期：2026-12-15。通过GitHub搜索`agent skills`，按stars降序查看高星标仓库，再选择与本合集任务相关且近期维护的参考。此方法不是全球完整榜单。

| 仓库 | 仓库级公开星标快照 | 最近推送日期（UTC） |
|---|---:|---|
| [anthropics/skills](https://github.com/anthropics/skills) | 208,059 | 2026-12-04 |
| [obra/superpowers](https://github.com/obra/superpowers) | 337,835 | 2026-12-12 |
| [blader/humanizer](https://github.com/blader/humanizer) | 80,715 | 2026-12-13 |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 84,440 | 2026-12-14 |

星标不能解释为单个Skill的使用量、安装量、点击量或销量。没有取得公开且口径可比的使用/点击排名，因此不宣称“十大最多人用”。高星标不代表功能已验证，也不代表上游认可本合集。

阅读参考Skill说明以识别核心任务范围，独立编写指令、脚本与合成数据，没有复制参考实现。Anthropic资料包含按文件指定的许可，不能假设整库MIT；本合集MIT只覆盖自己的文件。依赖各自适用上游许可。

Skill指导代理完成对应类别任务，可运行助手覆盖常见结构化流程。**没有逐功能复刻或完整替代所有参考项目的声明。**

| 本合集 | 参考任务 | 原创特色 | 助手未覆盖 |
|---|---|---|---|
| [星见网页工坊](skills/starlight-web-studio) | [frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | 轻量漫画边框、可切换中性主题、中文内容驱动、联系入口不伪造。 | 模板生成器不包含任意框架迁移、后端或自动部署。 |
| [星见网页实测台](skills/starlight-browser-proof) | [webapp-testing](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) | 计划默认不执行，失败停止、桌面与移动截图分开、不会把未运行写成通过。 | 没有内置启动服务器、跨浏览器矩阵或登录凭证管理。 |
| [星见表格实验室](skills/starlight-sheet-lab) | [xlsx](https://github.com/anthropics/skills/blob/main/skills/xlsx/SKILL.md) | 输入文本防公式注入、公式显式声明、未重算单独标记、人民币口径由用户确认。 | 助手不包含Excel计算引擎，不支持宏工作簿或完整历史版本比较。 |
| [星见PDF资料台](skills/starlight-pdf-desk) | [pdf](https://github.com/anthropics/skills/blob/main/skills/pdf/SKILL.md) | 页码轨迹、空文字页提示、中文PDF生成、原文件不覆盖。 | 助手没有OCR、表单填充、表格识别或密码破解；需要时按实际工具补充。 |
| [星见Word文档台](skills/starlight-word-desk) | [docx](https://github.com/anthropics/skills/blob/main/skills/docx/SKILL.md) | 中文交付核对、跨文本运行替换不静默破坏格式、正文内容与视觉检查分开。 | 助手不处理修订、批注、复杂页眉页脚或模板的无损往返。 |
| [星见演示舞台](skills/starlight-slide-stage) | [pptx](https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md) | 中性/星见/樱色主题、原生可编辑元素、逐页来源、讲者备注、长文字风险提示。 | 助手不提供PowerPoint渲染、任意模板保真或自动图片版权授权。 |
| [星见MCP铸造台](skills/starlight-mcp-foundry) | [mcp-builder](https://github.com/anthropics/skills/blob/main/skills/mcp-builder/SKILL.md) | 零依赖本地目录搜索起点、输入上限、结果有界、不会自动改客户端或创建密钥。 | 起点只实现stdio核心方法，不是完整SDK，不包含HTTP传输、OAuth或任意服务适配。 |
| [星见故障侦探](skills/starlight-bug-detective) | [systematic-debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md) | 假设逐条挂证据、未执行实验不冒充通过、交接清单适合中文协作。 | 记录助手本身不运行测试或自动找到根因，不提供系统监控代理。 |
| [星见文字编辑室](skills/starlight-voice-editor) | [humanizer](https://github.com/blader/humanizer/blob/main/SKILL.md) | 中英文事实护栏、原文与改稿数字/引用/链接对照，不出售所谓AI检测绕过。 | 规则提示不是AI检测器，不能自动核实观点、事实、人名或法律后果。 |
| [星见近期研究雷达](skills/starlight-research-radar) | [last30days](https://github.com/mvanhorn/last30days-skill/blob/main/skills/last30days/SKILL.md) | 中文证据星图、去追踪参数去重、过期/未知/未来日期分开、不把讨论热度当销量。 | 证据整理器不自动联网，不含付费社交平台抓取或全部平台覆盖；检索由代理现有工具执行。 |

参考源码链接见每款README。本合集不使用上游商标作为自身产品身份；星星角色为原创图形。
