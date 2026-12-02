# FerrisWheelLab · 摩天轮程序的修改与验证

AgentLab 本科实验入口页：**先做出一道算法题，再做四轮性质不同的改动，最后用两种简单办法追踪函数级来源。**

- 页面：`index.html`（自包含单页，基础样式复用 `labs/MemoryLab/index.html` 的 `<style>` 块）
- 原始材料：`D:\AI\DeepSeek\AgentLab\ZhangMinye\本科生任务包_摩天轮`（工作区材料，不随站点发布）
- 题目来源：[CSES 1090 Ferris Wheel](https://cses.fi/problemset/task/1090)

## 页面包含什么

1. **任务概况**：适合谁、第一个小任务、预计投入、第一次交付、后续方向、材料清单；四轮修改各自动到了什么（名字 / 文本 / 函数边界）。
2. **题目与判题**：题意、样例手算、数据范围；判题脚本的三项检查（110 功能用例、命令行、20 万规模）；参考实现（可展开、可复制）。
3. **四轮修改**：v1 改名字、v2 改排版、v3 拆文件、v4 换实现，各带要求、易错点与验收标准。
4. **实验记录**：每轮字段说明（函数对应关系是后面匹配实验的「实际答案」）、失败时怎么保存证据、四轮后要回答的两个问题。
5. **函数追踪**：`match_functions.py` 的规则（ast 取顶层函数、同名匹配、SequenceMatcher 相似度、阈值 0.60、并列排序）、两种办法对照表、输出格式示例、四对版本的对照表、实现提示。
6. **交付与自查**：四份材料 + 六项可勾选自查（带进度条）。
7. **接应与联系**：接应人张敏烨（`zhzhangminye@163.com`）、首次来信话术、任务边界。

## 可下载素材

`ferris_wheel_starter.zip`、`problem.txt`（题目原文）、`judge.py`、`reference/solution.py`、`record_template.txt`。

## 接应人

任务包作者张敏烨，邮箱 `zhzhangminye@163.com`（页面里是 `mailto:` 链接，任务卡与联系区各一处，另加一个「发邮件给接应人」按钮）。

## 维护

- 生成命令：`python _build/build_ferris_lab.py`（读取模板 + 基础 CSS，替换 `{{code:...}}`，写页面与素材，重建 zip）。
- 模板改动只需改 `_build/ferris_lab.template.html`，不要直接改生成出来的 `index.html`。
- 页面上的判题数字（110/110、CLI PASS、Large PASS 0.076s）来自对参考实现的实际运行。
