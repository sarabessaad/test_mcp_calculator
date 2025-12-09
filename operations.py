from mcp.server.fastmcp import FastMCP

mcp=FastMCP(
    name="Operations_server"
)

@mcp.tool()
def addition(a: int, b: int) -> int:
    """
    simple function that returns the sum of two integers
    """

    return a + b

@mcp.tool()
def soustraction(a: int, b: int) -> int:
    """
    simple function that returns the difference of two integers
    """

    return a - b

@mcp.tool()
def multiplication(a: int, b: int) -> int:
    """
    simple function that returns the product of two integers
    """

    return a * b

@mcp.tool()
def division(a: int, b: int) -> float:
    """
    simple function that returns the quotient of two integers
    """

    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b



if __name__ == "__main__":
    mcp.run(transport="stdio")
