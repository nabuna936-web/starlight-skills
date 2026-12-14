# Starlight Skills / 星见工作室

![原创星见系列封面](docs/assets/banner.svg)

**10个原创、免费、MIT开源的实用Agent Skills。** 面向中文办公与开发任务，附可运行Python助手、合成样例和有边界的结果报告。适用于支持SKILL.md的代理；已在Windows/Python3.11完成核心验证，其他系统需调整路径，未宣称全面兼容。

**[打开交互演示合集](https://nabuna936-web.github.io/starlight-skills/)** · [下载全部或单款](https://github.com/nabuna936-web/starlight-skills/releases/latest) · [热门参考与差异](RESEARCH.md) · [English](README.en.md)

欢迎[关注作者 nabuna936-web](https://github.com/nabuna936-web)，关注完全自愿。**免费使用无需关注、付款或提供API Key。** 需要Skill定制、安装或业务适配？[提交服务咨询](https://github.com/nabuna936-web/starlight-skills/issues/new?template=service.yml)，范围与报价另行确认，咨询不产生订单。

## 10款工具

| Skill | 核心用途 | 可运行助手的特色 |
|---|---|---|
| [星见网页工坊](skills/starlight-web-studio) | frontend-design | 轻量漫画边框、可切换中性主题、中文内容驱动、联系入口不伪造。 |
| [星见网页实测台](skills/starlight-browser-proof) | webapp-testing | 计划默认不执行，失败停止、桌面与移动截图分开、不会把未运行写成通过。 |
| [星见表格实验室](skills/starlight-sheet-lab) | xlsx | 输入文本防公式注入、公式显式声明、未重算单独标记、人民币口径由用户确认。 |
| [星见PDF资料台](skills/starlight-pdf-desk) | pdf | 页码轨迹、空文字页提示、中文PDF生成、原文件不覆盖。 |
| [星见Word文档台](skills/starlight-word-desk) | docx | 中文交付核对、跨文本运行替换不静默破坏格式、正文内容与视觉检查分开。 |
| [星见演示舞台](skills/starlight-slide-stage) | pptx | 中性/星见/樱色主题、原生可编辑元素、逐页来源、讲者备注、长文字风险提示。 |
| [星见MCP铸造台](skills/starlight-mcp-foundry) | mcp-builder | 零依赖本地目录搜索起点、输入上限、结果有界、不会自动改客户端或创建密钥。 |
| [星见故障侦探](skills/starlight-bug-detective) | systematic-debugging | 假设逐条挂证据、未执行实验不冒充通过、交接清单适合中文协作。 |
| [星见文字编辑室](skills/starlight-voice-editor) | humanizer | 中英文事实护栏、原文与改稿数字/引用/链接对照，不出售所谓AI检测绕过。 |
| [星见近期研究雷达](skills/starlight-research-radar) | last30days | 中文证据星图、去追踪参数去重、过期/未知/未来日期分开、不把讨论热度当销量。 |

## 3分钟开始

1. 在Release下载合集ZIP并解压；单款ZIP也能独立安装。需要Python3.11+，不需要管理员权限。
2. 在合集根目录选择你需要的一款，安装器拒绝覆盖已有Skill：

```sh
python scripts/install.py --list
python scripts/install.py --skill starlight-word-desk
```

3. 刷新Codex技能列表，给出任务和素材：

```text
使用 $starlight-word-desk，把项目说明整理成可编辑Word文档。
保留缺失资料为待确认，不虚构客户或验收结果。
```

安装只复制Skill，不自动装依赖。按所选Skill的README在隔离环境安装依赖；每款`examples/input.json`都是可运行的合成样例，用户不需要自己手写JSON。模型/API费用取决于所用服务，开源不代表模型调用免费。

## 演示与验证

二次元点缀为原创星星、漫画边框和可关闭主题，不把办公结果写成角色台词。Word/PPT需另做视觉渲染检查；表格公式未重算会标明；网页测试默认是未执行计划；研究索引不会冒充已做实时检索。

```sh
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements-dev.txt
.venv/Scripts/python.exe -m unittest discover -s tests -v
.venv/Scripts/python.exe scripts/demo_all.py --output new-demo
```

参考调研选择了`anthropics/skills`、`obra/superpowers`、`humanizer`、`last30days-skill`的相关任务。仓库星标不等于Skill使用/点击量；[对比页](RESEARCH.md)列明覆盖与未覆盖部分，不宣称与参考项目所有功能相同。

## 参与与服务

欢迎可复现问题、合成案例与翻译，[贡献指南](CONTRIBUTING.md)。Issue不要上传密钥、私人文档或真实客户资料。想传播这套工具？使用[一周发布素材](LAUNCH-KIT.md)的真实演示脚本；素材尚未代发，不保证流量和收入。

[MIT许可](LICENSE) · [第三方依赖](THIRD_PARTY.md) · [隐私](PRIVACY.md) · [变更记录](CHANGELOG.md)

可选GitHub Actions配置见[工作流示例](references/test-workflow.example.yml)，当前未自动启用；本地测试命令如上。
