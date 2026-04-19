from langgraph.graph import StateGraph, START, END
from .state import GraphState
from .nodes import detect_intent, analyze_error
from langgraph.checkpoint.memory import MemorySaver
def build_graph():
    graph = StateGraph(GraphState)
    

    graph.add_node("detect_intent", detect_intent)
    graph.add_node("analyze_error", analyze_error)

    graph.set_entry_point("detect_intent")

    graph.add_conditional_edges(
        "detect_intent",
        lambda state: state.get("intent", "unknown"),
        {
            "analyze_error": "analyze_error",
            "unknown": "__end__"
        }
    )
    
    graph.add_edge(START, 'detect_intent')
    graph.add_edge("analyze_error", END)


    return graph.compile(checkpointer=MemorySaver())