from typing import TypedDict,Literal, List, Union, Any
from langgraph.graph import StateGraph, START, END
from langchain_core.messages import HumanMessage, AIMessage


class RagAgentState(TypedDict):
    token: str
    messages: List[Union[HumanMessage,AIMessage]]
    document: Any = None
    error_log: List[str]


def upload_doc_or_retrieval_checker(state: RagAgentState) -> Literal["doc", "retrieval"]:

    if state.get("document") is None:
        return "retrieval"
    else:
        return "doc"
    
def human_message_checker(state:RagAgentState) -> Literal["yes", "no"]:

    last_message = state["messages"][-1]

    if last_message is not None and isinstance(last_message, HumanMessage):
        return "yes"
    else:
        return "no"


def doc_extract_info(state: RagAgentState) -> RagAgentState:

    print("this is a rag_extract_info Node")
    return state

def doc_chunking_and_embedding(state: RagAgentState) -> RagAgentState:

    print("this is a doc_chunking_and_embedding Node")
    return state

def upload_to_pg_vector(state: RagAgentState) -> RagAgentState:

    print("this is a upload_to_pg_vector Node")
    return state


def prompt_chunking_and_embedding(state: RagAgentState) -> RagAgentState:

    print("this is a prompt_chunking_and_embedding Node")
    return state
    

def retrieve_from_pg_vector(state: RagAgentState) -> RagAgentState:

    print("this is a retrieve_from_pg_vector Node")
    return state



graph = StateGraph(RagAgentState)

graph.add_node('doc_extract_info_node', doc_extract_info)
graph.add_node('doc_chunking_and_embedding_node', doc_chunking_and_embedding)
graph.add_node('upload_to_pg_vector_node', upload_to_pg_vector)
graph.add_node('prompt_chunking_and_embedding_node', prompt_chunking_and_embedding)
graph.add_node('retrieve_from_pg_vector', retrieve_from_pg_vector)

graph.add_conditional_edges(START,upload_doc_or_retrieval_checker, {
    "retrieval": "prompt_chunking_and_embedding_node" ,
    "doc": "doc_extract_info_node"
})

graph.add_edge('doc_extract_info_node','doc_chunking_and_embedding_node')
graph.add_edge('doc_chunking_and_embedding_node','upload_to_pg_vector_node')

graph.add_conditional_edges('upload_to_pg_vector_node', human_message_checker, {
    "yes": "prompt_chunking_and_embedding_node",
    "no":END
})

graph.add_edge('prompt_chunking_and_embedding_node','retrieve_from_pg_vector')
graph.add_edge('retrieve_from_pg_vector',END)

app = graph.compile()

app.invoke({ "token": "user", "messages": [HumanMessage(content="what is ML")] })



