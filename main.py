from fastmcp import FastMCP
import random


mcp = FastMCP("Remote add server")
    
@mcp.tool()
def add (a :int, b:int):
    return a + b

@mcp.tool()
def random_number(min_val: int = 1, max_val: int = 100) -> int :
    return random.randint(min_val, max_val)

@mcp.resource("info://server")  # Changed: expense:// → expense:///
def server_info() -> str:
    info = {
        "name" : "Simple calculator server_info"   ,
        "version" : "1.0.0",
        "tools" : [ "add","random_number"],
        "author" : "Rajnish Verma"
    }
    return str(info)

# Start the server
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
    # mcp.run()