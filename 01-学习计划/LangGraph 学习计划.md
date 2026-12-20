# LangGraph 学习计划

[[学习首页]] · [[如何在 Obsidian 做技术笔记]] · [[状态更新对照实验]]

**起点**　会 Python 基础语法，能读懂多数代码，能借助 AI 开发。重点练独立预测执行顺序、定位错误和选择状态结构。第一周直接写图，遇到类型注解再补 Python。

**目标**　用四个学习周完成一个本地文本审校工作流。先用固定规则模拟审校，做到可重复测试，再选接模型。验收以能否独立完成任务为准。课程分集按[公开目录](https://dragonxjy.github.io/ai-note/langgraph/README)整理，起点为 [B 站原课](https://www.bilibili.com/video/BV1z3NY66EY1/)。以下是选学路线，未要求四周刷完 132 集。

```mermaid
flowchart TD
  A[Python 函数和字典] --> B[第 1 周 节点与状态]
  B --> C{能预测状态变化吗}
  C -->|还不能| D[对比覆盖与拼接]
  D --> C
  C -->|能| E[第 2 周 分支和有上限的循环]
  E --> F[第 3 周 检查点和人工确认]
  F --> G[第 4 周 流式观察与综合测试]
  G --> H[脱离教程重建核心流程]
```

## 第一周 · 每晚 2 小时起步

默认每晚回忆 10 分钟、看课 30 分钟、补 Python 20 分钟、实验 45 分钟、复盘 15 分钟。有第三个小时就换一道题。环境配置耗时过长时，下一晚从断点继续。

| 晚次 | 课程和基础 | 当晚完成的事 |
| --- | --- | --- |
| 1 | [P1–7](https://www.bilibili.com/video/BV1z3NY66EY1/?p=1) 按需查环境，[P8–10](https://www.bilibili.com/video/BV1z3NY66EY1/?p=8) 三要素 | 确认解释器能导入 StateGraph。画出输入、清洗、输出，口述节点和边的职责 |
| 2 | [P11–13](https://www.bilibili.com/video/BV1z3NY66EY1/?p=11) 函数返回值、TypedDict | 先跑原例。关掉示例，写一个去首尾空格的单节点图，验证空字符串 |
| 3 | [P16–18](https://www.bilibili.com/video/BV1z3NY66EY1/?p=16) Annotated 与列表加法 | 完成 [[状态更新对照实验]]，先猜三组结果，记录一次误判或说明预测依据 |
| 4 | [P19–20](https://www.bilibili.com/video/BV1z3NY66EY1/?p=19) 节点读取与更新 | [[双节点文本审校实验]]。两个节点分别清洗和检查长度。保留原文、处理后文本、操作日志 |
| 5 | [P21–23](https://www.bilibili.com/video/BV1z3NY66EY1/?p=21) 并行与状态 | 画出两个节点分别读写哪些字段。先写不同字段，再尝试同一字段，记录差异 |
| 6 | 不看源码，允许查 API | 从空文件重建两节点图。用空白、正常、超长文本写三个测试 |
| 7 | 复测或休息 | 讲清为什么日志可能重复。能改成只保留最后一次记录再进入下一周 |

P14–15 的其他数据结构和 P24–27 的细节留作回查。若尚未独立完成两节点图，先减少节点数量，把每次状态变化打印出来。

## 后三周 · 每周交付一个可运行版本

| 阶段 | 优先学习 | 实验与过关条件 |
| --- | --- | --- |
| 第 2 周 · 控制流 | [P28–32](https://www.bilibili.com/video/BV1z3NY66EY1/?p=28) 和 [P40–44](https://www.bilibili.com/video/BV1z3NY66EY1/?p=40) | 空白直接退回，正常通过，超长进入修改。故意让修改无效，达到两次上限必须结束 |
| 第 3 周 · 持久化与中断 | [P56–60](https://www.bilibili.com/video/BV1z3NY66EY1/?p=56)、[P68–69](https://www.bilibili.com/video/BV1z3NY66EY1/?p=68)、[P84–91](https://www.bilibili.com/video/BV1z3NY66EY1/?p=84) | 先在同一进程用两个线程标识交替输入，确认记录隔离。超限暂停，模拟人工通过和拒绝。进程重启恢复另选持久化后端验证 |
| 第 4 周 · 观察与重构 | [P107–112](https://www.bilibili.com/video/BV1z3NY66EY1/?p=107)、[P114–118](https://www.bilibili.com/video/BV1z3NY66EY1/?p=114) | 打印节点执行轨迹，定位一次重复处理。将检查和修改封装为子图，比较重构前后同一组输入的输出 |

每周前两次学习看课并复现，中间两次改需求，第五次整合，第六次关掉示例重做，第七次复盘或休息。需要数据库时回看 P61–67。工具、部署和其余高级章节按下一阶段需求选学。

**下个月若能全天学习**，从当时进度续上。上午 2 小时学新机制，下午 2 小时独立实现，另用 1 小时故意制造错误并排查，晚间 30 分钟复测。不必同时增加新专题。

## 综合练习 · 文本审校器

```mermaid
flowchart TD
  A[清洗文本] --> B{清洗后为空吗}
  B -->|是| C[退回并说明原因]
  B -->|否| D{长度符合要求吗}
  D -->|是| E[输出文本和处理记录]
  D -->|否| F{已经修改两次吗}
  F -->|否| G[修改文本并计数]
  G --> D
  F -->|是| H[人工确认]
  H -->|通过| E
  H -->|拒绝| C
```

先约定长度上限为 20 个字符，每轮删除末尾 5 个字符，仅用来测试控制流。用 20、21、30、31 个字符分别验证直接通过、修改一次、修改两次、转人工。再加入全空格和人工拒绝两个案例。

## 每次结束填一行

| 日期 | 学到哪一集 | 独立做出的结果或实验链接 | 下次卡点 |
| --- | --- | --- | --- |
| | | | |

次日重写关键函数，第 3 天改一个条件，第 7 天做综合题。把最难的一题写进学习日志并设截止日期。请 AI 一次只给一个提示，能解释失败原因后再参考完整实现。

查证入口：[Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) · [持久化](https://docs.langchain.com/oss/python/langgraph/persistence) · [中断](https://docs.langchain.com/oss/python/langgraph/interrupts) · [流式执行](https://docs.langchain.com/oss/python/langgraph/streaming)
