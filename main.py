import random
from fastmcp import FastMCP

mcp = FastMCP(name="Demo server")

@mcp.tool
def roll_dice(n_dice: int = 1) -> list[int]:
    """Roll n_dice 6 sided dice and return the resulsts."""
    return [random.randint(1,6) for _ in range(n_dice)]


@mcp.tool
def add_number(a:float, b: float) -> float:
    """Add two number together"""
    return a + b

# Start the server
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)