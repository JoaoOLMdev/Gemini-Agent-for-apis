import os
from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.api import CustomApiTools
from dotenv import load_dotenv


def build_agent(model_id: str = "gemini-flash-latest") -> Agent:
    """
    Constrói um Agent Agno usando o modelo Gemini do Google.
    Certifique-se de ter a chave GEMINI_API_KEY no seu arquivo .env.
    """
    load_dotenv()

    model = Gemini(id=model_id, api_key=os.getenv("GEMINI_API_KEY"))
    tools = [CustomApiTools(base_url=os.getenv("API_ROUTE_URL"), enable_make_request=True)]
    

    return Agent(
        model=model,
        tools=tools,
        markdown=True
    )

def main():
    agent = build_agent()

    messages = [
        {
            "role": "user",
            "content": "Você é um chatbot que ajudará o usuário da aplicação a encontrar de maneira simples e rápida qual prestador de serviços disponivel na /providers está mais apto a realizer o serviços o qual o usuário necessita",
        },
        {"role": "user", "content": "preciso contratar alguém para fazer uma limpeza após uma festa"},
    ]

    agent.print_response(messages, stream=True)


if __name__ == "__main__":
    main()
