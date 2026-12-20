from operator import add
from typing import Annotated, TypedDict

from langgraph.graph import END, START, StateGraph


class Review(TypedDict, total=False):
    original: str
    cleaned: str
    verdict: str
    log: Annotated[list[str], add]


def clean(state: Review) -> Review:
    return {"cleaned": state["original"].strip(), "log": ["清洗"]}


def check_length(state: Review) -> Review:
    size = len(state["cleaned"])
    if size == 0:
        verdict = "空白"
    elif size > 5:
        verdict = "超长"
    else:
        verdict = "通过"
    return {"verdict": verdict, "log": ["检查长度"]}


builder = StateGraph(Review)
builder.add_node("clean", clean)
builder.add_node("check_length", check_length)
builder.add_edge(START, "clean")
builder.add_edge("clean", "check_length")
builder.add_edge("check_length", END)
graph = builder.compile()


if __name__ == "__main__":
    cases = [
        ("  今天下雨了  ", "今天下雨了", "通过"),
        (" \t ", "", "空白"),
        (" 早安 ", "早安", "通过"),
        ("今天下大雨了", "今天下大雨了", "超长"),
    ]
    for original, cleaned, verdict in cases:
        print(f"\n原文 {original!r}")
        for state in graph.stream({"original": original, "log": []}, stream_mode="values"):
            print(state)
        assert state["original"] == original
        assert state["cleaned"] == cleaned
        assert state["verdict"] == verdict
        assert state["log"] == ["清洗", "检查长度"]
    print("\n四组测试全部通过")
