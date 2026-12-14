# 星见网页实测台 / starlight-browser-proof

使用浏览器验证本地网页的可见元素与操作流程，保存逐步结果、截图和错误，区分计划与实际执行。

**特色：计划默认不执行，失败停止、桌面与移动截图分开、不会把未运行写成通过。**

[查看合成演示](https://nabuna936-web.github.io/starlight-skills/demo/starlight-browser-proof/) · [返回合集](https://github.com/nabuna936-web/starlight-skills)

## 安装与运行

在解压后的本Skill目录，用Python3.11+运行：

```sh
python scripts/install.py
```

刷新Codex技能列表后使用 `$starlight-browser-proof`。安装器支持CODEX_HOME与`--skills-dir`，拒绝覆盖同名目录。安装本身不会安装第三方库。

直接试运行：

```sh
python -m venv .venv
# Windows：.venv\Scripts\python.exe；macOS/Linux：.venv/bin/python
.venv/Scripts/python.exe -m pip install -r requirements.txt
.venv/Scripts/python.exe scripts/run.py examples/input.json --output new-report
```

网页助手默认只生成计划。准备浏览器运行时：`python -m playwright install chromium`；在已启动且获准的本地网页上添加`--run`执行。远程目标另需`--allow-remote`。

输出的HTML报告支持筛选与打印。示例使用合成数据；示例为测试计划，not_run不是通过结果。

## 能力边界

没有内置启动服务器、跨浏览器矩阵或登录凭证管理。 具体适用范围见SKILL.md；没有声称与参考项目所有高级能力完全相同。

## 参考与原创

调研过[anthropics/skills的webapp-testing](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md)所服务的核心任务。本包的指令、代码、合成数据和星星图形为原创，没有复制上游实现或宣称其背书。[调研与差异](https://github.com/nabuna936-web/starlight-skills/blob/main/RESEARCH.md)。

## English

An original, MIT-licensed Agent Skill for webapp testing workflows. Includes a runnable Python helper, synthetic inputs and an honest report of what was and was not executed. Optional anime-inspired styling does not affect business results. Follow SKILL.md for task-specific decisions; helper scope is narrower than the reference ecosystem.

欢迎[自愿关注作者](https://github.com/nabuna936-web)。需要相关Skill、安装或业务流程定制？[提交服务咨询](https://github.com/nabuna936-web/starlight-skills/issues/new?template=service.yml)。使用免费开源版本无需关注或付款，咨询不产生订单。
