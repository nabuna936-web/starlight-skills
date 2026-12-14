# 星见近期研究雷达 / starlight-research-radar

围绕指定主题研究最近一段时间的公开信息，交付带日期、来源、摘录和不确定性的研究简报。

**特色：中文证据星图、去追踪参数去重、过期/未知/未来日期分开、不把讨论热度当销量。**

[查看合成演示](https://nabuna936-web.github.io/starlight-skills/demo/starlight-research-radar/) · [返回合集](https://github.com/nabuna936-web/starlight-skills)

## 安装与运行

在解压后的本Skill目录，用Python3.11+运行：

```sh
python scripts/install.py
```

刷新Codex技能列表后使用 `$starlight-research-radar`。安装器支持CODEX_HOME与`--skills-dir`，拒绝覆盖同名目录。安装本身不会安装第三方库。

直接试运行：

```sh
python -m venv .venv
# Windows：.venv\Scripts\python.exe；macOS/Linux：.venv/bin/python
# 本助手只需Python标准库
.venv/Scripts/python.exe scripts/run.py examples/input.json --output new-report
```



输出的HTML报告支持筛选与打印。示例使用合成数据；请核对实际生成的业务文件。

## 能力边界

证据整理器不自动联网，不含付费社交平台抓取或全部平台覆盖；检索由代理现有工具执行。 具体适用范围见SKILL.md；没有声称与参考项目所有高级能力完全相同。

## 参考与原创

调研过[mvanhorn/last30days-skill的last30days](https://github.com/mvanhorn/last30days-skill/blob/main/skills/last30days/SKILL.md)所服务的核心任务。本包的指令、代码、合成数据和星星图形为原创，没有复制上游实现或宣称其背书。[调研与差异](https://github.com/nabuna936-web/starlight-skills/blob/main/RESEARCH.md)。

## English

An original, MIT-licensed Agent Skill for last30days workflows. Includes a runnable Python helper, synthetic inputs and an honest report of what was and was not executed. Optional anime-inspired styling does not affect business results. Follow SKILL.md for task-specific decisions; helper scope is narrower than the reference ecosystem.

欢迎[自愿关注作者](https://github.com/nabuna936-web)。需要相关Skill、安装或业务流程定制？[提交服务咨询](https://github.com/nabuna936-web/starlight-skills/issues/new?template=service.yml)。使用免费开源版本无需关注或付款，咨询不产生订单。
