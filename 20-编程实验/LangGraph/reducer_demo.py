from importlib.metadata import version
from operator import add
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END


class Latest(TypedDict):
    log: list[str]


class History(TypedDict):
    log: Annotated[list[str], add]


def run(schema, full=False):
    def first(state):
        return {"log": ["A"]}

    def second(state):
        return {"log": state["log"] + ["B"] if full else ["B"]}

    graph = StateGraph(schema)
    graph.add_node("first", first)
    graph.add_node("second", second)
    graph.add_edge(START, "first")
    graph.add_edge("first", "second")
    graph.add_edge("second", END)
    return graph.compile().invoke({"log": []})["log"]


if __name__ == "__main__":
    print("langgraph", version("langgraph"))
    for schema, full, expected in [
        (Latest, False, ["B"]),
        (History, False, ["A", "B"]),
        (History, True, ["A", "A", "B"]),
    ]:
        result = run(schema, full)
        print(schema.__name__, full, result)
        assert result == expected

