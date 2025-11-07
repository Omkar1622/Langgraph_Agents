from typing import Literal

def extract_role_from_token(token: str) -> Literal["user", "advisor", None]:

    if(token == "omkar"):
        return "user"
    elif(token == "shreyas"):
        return "advisor"
    else:
        return None
    