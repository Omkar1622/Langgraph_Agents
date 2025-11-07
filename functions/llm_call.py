from typing import List, Union, Literal
from langchain_core.messages import HumanMessage, AIMessage

def llm_agent_type_router(messages: List[Union[HumanMessage,AIMessage]]) -> Literal["chatbot", "rag", None]:

    # invoke the llm and get the corresponding output
    llm_response = "chatbot"

    if(llm_response == "rag"):
        return "rag"
    elif(llm_response == "chatbot"):
        return "chatbot"
    else:
        return None


