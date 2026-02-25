from openai import OpenAI

from core import settings

def llm_agent(prompt_file_path: str, llm:str , base_url: str= settings.base_url, api_key: str= settings.api_key, **args):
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
        
    
    client = OpenAI(
        base_url=base_url,
        api_key=api_key,
        default_headers={
            "HTTP-Referer": "http://localhost:5000",
            "X-Title": "My Python App"
        }
    )

    
    response = client.chat.completions.create(
        model=llm,
        messages=[
            {"role": "system", "content": prompt}
        ]
    )

    return response.choices[0].message.content