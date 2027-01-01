# Roda os casos fictícios nas três versões do prompt e salva as respostas.
import json
import os
import sys
import time
from datetime import datetime

from dotenv import load_dotenv
from google import genai

from rodar_prompt import MARCADOR

PAUSA_SEGUNDOS = 5  # evita estourar o limite de chamadas por minuto


def carregar_prompt(versao: int) -> str:
    with open(f"prompts/prompt_classificacao_v{versao}.md", encoding="utf-8") as f:
        conteudo = f.read()
    inicio = conteudo.index("```text") + len("```text")
    return conteudo[inicio:conteudo.index("```", inicio)].strip()


def main() -> None:
    load_dotenv()
    chave, modelo = os.getenv("GEMINI_API_KEY"), os.getenv("GEMINI_MODEL")
    if not chave or not modelo:
        sys.exit("Erro: preencha GEMINI_API_KEY e GEMINI_MODEL no .env.")
    with open("testes/casos_intermediario.json", encoding="utf-8") as f:
        casos = json.load(f)
    client = genai.Client(api_key=chave)
    agora = datetime.now()
    saida = f"testes/respostas_{agora:%Y%m%d_%H%M%S}.md"
    with open(saida, "w", encoding="utf-8") as f:
        f.write(f"# Respostas\n\nModelo: {modelo}. Data: {agora:%d/%m/%Y %H:%M}.\n")
        for caso in casos:
            for versao in (1, 2, 3):
                prompt = carregar_prompt(versao).replace(MARCADOR, caso["mensagem"])
                try:
                    texto = client.models.generate_content(model=modelo, contents=prompt).text
                except Exception as erro:
                    texto = f"ERRO na chamada: {erro}"
                f.write(f"\n## Caso {caso['id']}, v{versao}\n\n```text\n{texto}\n```\n")
                f.flush()
                print(f"Caso {caso['id']} v{versao} concluído")
                time.sleep(PAUSA_SEGUNDOS)
    print(f"Respostas salvas em {saida}")


if __name__ == "__main__":
    main()