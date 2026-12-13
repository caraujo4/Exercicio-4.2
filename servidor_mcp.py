import httpx
from mcp.server.mcpserver import MCPServer

API = "http://localhost:8000"
mcp = MCPServer("tarefas-mcp", log_level="WARNING")


@mcp.tool()
def criar_tarefa(titulo: str) -> dict:
    """Cria uma tarefa na API e devolve a tarefa criada."""
    resposta = httpx.post(f"{API}/tarefas", json={"titulo": titulo}, timeout=10)
    resposta.raise_for_status()
    return resposta.json()


@mcp.tool()
def listar_tarefas() -> list:
    """Consulta a API e devolve a lista de tarefas."""
    resposta = httpx.get(f"{API}/tarefas", timeout=10)
    resposta.raise_for_status()
    return resposta.json()


if __name__ == "__main__":
    mcp.run()