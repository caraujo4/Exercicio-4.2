import asyncio
import json
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main() -> dict:
    servidor = StdioServerParameters(
        command=sys.executable,
        args=["servidor_mcp.py"],
    )

    async with stdio_client(servidor) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()

            ferramentas = await sessao.list_tools()
            criar = await sessao.call_tool(
                "criar_tarefa",
                {"titulo": "tarefa via mcp"},
            )
            if criar.is_error:
                raise RuntimeError(f"Falha ao criar a tarefa: {criar.content}")

            listar = await sessao.call_tool("listar_tarefas", {})
            if listar.is_error:
                raise RuntimeError(f"Falha ao listar as tarefas: {listar.content}")

            tarefa = json.loads(criar.content[0].text)
            tarefas = []
            for bloco in listar.content:
                valor = json.loads(bloco.text)
                if isinstance(valor, list):
                    tarefas.extend(valor)
                else:
                    tarefas.append(valor)

            return {
                "tools": [ferramenta.name for ferramenta in ferramentas.tools],
                "criar_resultado": tarefa,
                "listar_resultado": tarefas,
            }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main())))