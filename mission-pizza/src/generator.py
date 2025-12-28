import yaml
import sys
import os

# Template for the generated MCP server
MCP_SERVER_TEMPLATE = """
from mcp.server.fastmcp import FastMCP
from src.backend import PizzaBackend
import asyncio

# Initialize FastMCP Server
mcp = FastMCP("MissionPizza")

{tools_code}

def main():
    print("Starting Mission Pizza MCP Server...")
    mcp.run()

if __name__ == "__main__":
    main()
"""

TOOL_TEMPLATE = """
@mcp.tool()
async def {operation_id}({args}) -> dict:
    \"\"\"
    {description}
    \"\"\"
    # Auto-generated implementation
    # Maps to Backend method: {operation_id}
    try:
        if hasattr(PizzaBackend, "{operation_id}"):
            method = getattr(PizzaBackend, "{operation_id}")
            # Call with keyword arguments
            result = await method({call_args})
            return result
        else:
            return {{"error": "Method not implemented in backend"}}
    except Exception as e:
        return {{"error": str(e)}}
"""

def generate_tool_code(path, method, details):
    operation_id = details.get('operationId', f"{method}_{path.replace('/', '_')}")
    description = details.get('summary', 'No description provided')
    
    # Analyze parameters
    args_list = []
    call_args_list = []
    
    # 1. Path Parameters
    if 'parameters' in details:
        for param in details['parameters']:
            if param['in'] == 'path':
                p_name = param['name']
                p_type = 'str' # Simplification
                args_list.append(f"{p_name}: {p_type}")
                call_args_list.append(f"{p_name}={p_name}")

    # 2. Request Body (JSON)
    if 'requestBody' in details:
        content = details['requestBody'].get('content', {})
        if 'application/json' in content:
            schema = content['application/json']['schema']
            # If it's a ref, we'd look it up. For this simplified generator, 
            # we assume the backend matches the flattened args or we accept **kwargs.
            # But let's try to extract specific keys if possible, or just accept known ones.
            # For our specific spec, we know the keys. 
            # In a generic generalizer, we'd parse the schema definitions.
            # Here I'll add specific known args for our demo or generic 'kwargs' if complex.
            
            # HACK: Hardcoding introspection for simplicity of this "Proof of Concept" generator
            # Real one would parse 'components/schemas'
            if 'pizza_name' in str(schema): # Primitive check
                args_list.append("pizza_name: str")
                call_args_list.append("pizza_name=pizza_name")
            if 'size' in str(schema):
                args_list.append("size: str")
                call_args_list.append("size=size")
            if 'customer_name' in str(schema):
                args_list.append("customer_name: str = 'Anonymous'")
                call_args_list.append("customer_name=customer_name")

    args_str = ", ".join(args_list)
    call_args_str = ", ".join(call_args_list)

    return TOOL_TEMPLATE.format(
        operation_id=operation_id,
        args=args_str,
        description=description,
        call_args=call_args_str
    )

def main():
    spec_path = "specs/pizza_openapi.yaml"
    output_path = "src/pizza_mcp_server.py"
    
    if not os.path.exists(spec_path):
        print(f"Error: Spec file not found at {spec_path}")
        return

    print(f"Reading OpenAPI spec from {spec_path}...")
    with open(spec_path, 'r') as f:
        spec = yaml.safe_load(f)

    tools_code = []
    
    paths = spec.get('paths', {})
    for path, methods in paths.items():
        for method, details in methods.items():
            print(f"Generating tool for {method.upper()} {path}...")
            code = generate_tool_code(path, method, details)
            tools_code.append(code)

    full_server_code = MCP_SERVER_TEMPLATE.format(
        tools_code="\n".join(tools_code)
    )

    with open(output_path, 'w') as f:
        f.write(full_server_code)
    
    print(f"Successfully generated MCP server at {output_path}")

if __name__ == "__main__":
    main()
