from typing import TypedDict, Optional

class GraphState(TypedDict):
    input: str
    intent: Optional[str]
    result: Optional[str]