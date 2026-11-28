from mcpresource.resourcehub import get_conf_RED
from fastmcp import FastMCP

mike_mcp = FastMCP("SUPER MCP DEL MIKE PARA HACKEAR REDES LOCALES")


@mike_mcp.tool
def testa() -> str:
    return get_conf_RED()