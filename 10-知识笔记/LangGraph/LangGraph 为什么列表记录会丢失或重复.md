# LangGraph 为什么列表记录会丢失或重复

> [!abstract] 先看字段，再看节点
> 两个节点顺序写同一个列表字段时，默认更新会替换旧值。字段使用列表加法合并时，节点只需返回新记录。把旧记录也返回，会再拼接一次。

## 我该检查哪一行

```python
log: list[str]                  # 只保留本次写入
log: Annotated[list[str], add]  # 把本次写入拼到原列表后面
```

这是两种可选声明，分别放在不同的状态定义中。add 来自 operator。TypedDict 描述字段，LangGraph 读取 Annotated 里的合并规则。

## 一个容易忽略的反例

第二个节点收到 A，若返回 A、B，列表拼接的计算就是 **旧 A 加上返回的 A、B**。出现两个 A 时，先看节点是否又带回了历史。不要直接去重，重复的值也可能代表两次真实事件。

只验证了顺序节点和普通字符串列表。并行写入、消息按 ID 合并要另外测试。

证据来自 [[状态更新对照实验]] · [课程 P16](https://www.bilibili.com/video/BV1z3NY66EY1/?p=16) · [官方 Reducers](https://docs.langchain.com/oss/python/langgraph/graph-api#reducers)

## 自测

初始记录为 X，两个节点分别只返回 A、B，换两种字段定义后各剩什么？

> [!question]- 看推导，再改代码验证
> 默认更新只留下 B。列表拼接依次保留 X、A、B。试着把实验脚本的初始值换掉，并同步调整断言。

[[如何在 Obsidian 做技术笔记]] · [[LangGraph 学习计划]]
