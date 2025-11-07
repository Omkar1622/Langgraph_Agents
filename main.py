from langgraph.graph import StateGraph, START, END
from typing import TypedDict, List, Union, Literal
from langchain_core.messages import HumanMessage, AIMessage
from functions.auth import extract_role_from_token
from functions.llm_call import llm_agent_type_checker_function

class AgentState(TypedDict):
    token: str
    messages: List[Union[HumanMessage,AIMessage]]
    selected_agent_type: Literal["chatbot", "rag", END]
    error_log: List[str]

def token_checker(state: AgentState) -> Literal["user", "advisor", END]:
    role = extract_role_from_token(state["token"])

    state["error_log"] = []

    if(role == None):
        state["error_log"].append("role is not specified")
        return END
    elif(role == 'user'):
        return "user"
    else:
        return "advisor"

def llm_agent_type_checker(state: AgentState) -> Literal["chatbot", "rag", END]:

    llm_type = llm_agent_type_checker_function(state["messages"])
    
    if(llm_type == None):
        return END
    
    state["selected_agent_type"] = llm_type

    if( llm_type == "rag" ):
        return "rag"
    elif( llm_type == "chatbot"):
        return "chatbot"
    



def user(state: AgentState) -> AgentState:

    print("This is User Node")
    return state

def advisor(state: AgentState) -> AgentState:

    print("This is Advisor Node")
    return state



graph = StateGraph(AgentState)

graph.add_node('user_node', user)
graph.add_node('advisor_node', advisor)

graph.add_conditional_edges(START, token_checker, {
    END:END,
    "user": "user_node",
    "advisor": "advisor_node"
})


app = graph.compile()




# from IPython.display import display,Image
# display(Image(app.get_graph().draw_mermaid_png()))