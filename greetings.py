from mcp.server.fastmcp import FastMCP

mcp=FastMCP(
    name="Greeting_server"
)

@mcp.tool()
def say_hello(name: str) -> str:
    """
    simple function that returns a greeting
    """

    return f"Hello {name}, welcome to the greeting server"



if __name__ == "__main__":
    mcp.run(transport="stdio")
