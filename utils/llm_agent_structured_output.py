from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from pydantic import BaseModel

from core import settings

def llm_agent_structured_output(prompt_file_path: str, llm:str, output_structure: BaseModel, base_url: str= settings.base_url, api_key: str= settings.api_key, **args):
    with open(prompt_file_path, 'r', encoding='utf-8') as file:
        prompt = file.read()

    for k, v in args.items():
        if(v == ""):
            continue
        prompt = f"""
{prompt}

### {k} : 
\n{v}
""" 
        
    model = ChatOpenAI(
        model=llm,
        base_url=base_url,
        api_key=api_key,
        temperature=0
    )

    agent = model.with_structured_output(output_structure, method="json_mode")

    result = agent.invoke(prompt)

    return result