# Architecture Document

## Design Philosophy
The system is designed to bridge the gap between legacy REST APIs and modern AI Agents using the Model Context Protocol (MCP).

### 1. OpenAPI to MCP Generator
The core of the solution is the Generator (`src/generator.py`).
- **Input**: OpenAPI 3.0 specification.
- **Logic**: 
    - Parsers paths and operations.
    - Extracts parameter types and descriptions.
    - Generates Python code wrapped in `@mcp.tool` decorators.
- **Output**: A standalone Python MCP server executable.

### 2. Multi-Agent System
We use a Hierarchical / Handoff pattern.
- **Ordering Agent**: Capabilities-focused (Menu, Order). It holds the context of the user's desire (Pizza type).
- **Scheduling Agent**: Service-focused. It holds the capability to interact with the Calendar.
- **Communication**: 
    - The Ordering Agent returns a structured result (JSON) combined with a summary.
    - The Main Coordinator (`main.py`) detects a successful order and passes the transaction object to the Scheduling Agent.

## Future Improvements
- **Real LLM Integration**: The `SimulatedLLM` class is a placeholder. A production version would use `mcp.ClientSession` connected to an LLM provider.
- **Dynamic Spec Updates**: The generator could listen for spec changes and hot-reload the server.
- **Complex Auth**: Currently assumes internal network. OAuth2 support would be added to the MCP layer.
