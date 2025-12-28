# Mission Pizza AI Integration

This project demonstrates an automated pipeline to expose Pizza APIs to AI Agents using the Model Context Protocol (MCP) and showcases a cooperating multi-agent workflow.

## Project Structure

- `specs/`
    - `pizza_openapi.yaml`: The source of truth for the Pizza API.
- `src/`
    - `generator.py`: **Core Tool**. Converts OpenAPI YAML -> MCP Server Python code.
    - `backend.py`: Mock database and logic for the Pizza shop.
    - `pizza_mcp_server.py`: The **Generated** MCP server.
    - `calendar_mcp_server.py`: A secondary MCP server for scheduling deliveries.
    - `agents/`
        - `ordering_agent.py`: Agent that converses with the user and calls Pizza tools.
        - `scheduling_agent.py`: Agent that coordinates with the Ordering Agent to book delivery slots.
        - `utils.py`: Simulated LLM logic for the demo (no API keys required).
    - `main.py`: The demo runner.

## Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Generator** (Optional, file already generated)
   This reads `specs/pizza_openapi.yaml` and creates `src/pizza_mcp_server.py`.
   ```bash
   python src/generator.py
   ```

3. **Run the Demo**
   This launches the simulation: User -> Ordering Agent -> Scheduling Agent.
   ```bash
   python src/main.py
   ```

## Key Features

- **OpenAPI to MCP Automation**: The `generator.py` script dynamically builds an MCP compatible server from standard OpenAPI specs.
- **Agent Interoperability**: The `OrderingAgent` passes structured data to the `SchedulingAgent`.
- **Protocol Fidelity**: The system mimics MCP tool calling convetions.

## Notes
- The Agents use a `SimulatedLLM` class to work offline. In a real scenario, this is replaced by an `OpenAI` or `Anthropic` client class with the same interface.
