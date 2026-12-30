
import os
import sys

from dotenv import load_dotenv
from google import genai

MARCADOR = "{{INSIRA_AQUI_A_MENSAGEM_FICTICIA}}"
ARQUIVO_PROMPT = "prompts/prompt_classificacao_v1.md"


def carregar_prompt() -> str:
    """Pega o texto que fica entre ```text e ``` no arquivo do prompt."""
    with open(ARQUIVO_PROMPT, encoding="utf-8") as f:
        conteudo = f.read()
    inicio = conteudo.index("```text") + len("```text")
    fim = conteudo.index("```", inicio)
    return conteudo[inicio:fim].strip()


def main() -> None:
    load_dotenv()
    chave, modelo = os.getenv("GEMINI_API_KEY"), os.getenv("GEMINI_MODEL")
    if not chave or not modelo:
        sys.exit("Erro: preencha GEMINI_API_KEY e GEMINI_MODEL no .env.")
    mensagem = input("Mensagem fictícia do estudante: ").strip()
    if not mensagem:
        sys.exit("Erro: a mensagem não pode estar vazia.")
    prompt = carregar_prompt().replace(MARCADOR, mensagem)

    
    client = genai.Client(api_key=chave)

    resposta = client.models.generate_content(
        model=modelo,
        contents=prompt
    )
    print(f"\n{resposta.text}")

if __name__ == "__main__":
    main()