# Agent Guide: MCP Chat

This repository contains a CLI chat application that integrates Google Gemini with MCP (Model Context Protocol) servers.

## Essential Commands

### Environment Setup
The project uses `uv` for dependency management.
- **Initialize environment**: `uv venv`
- **Install dependencies**: `uv pip install -e .`
- **Configuration**: Create a `.env` file with `GEMINI_API_KEY` and optionally `GEMINI_MODEL` (defaults to `gemini-2.0-flash`).

### Running the Application
- **Standard execution**: `uv run main.py`
- **With additional MCP servers**: `uv run main.py server_script.py`
- **Running the internal server standalone**: `uv run mcp_server.py`

## Code Organization

- `main.py`: Application entry point. Orchestrates Gemini and MCP client initialization.
- `mcp_client.py`: Implementation of the MCP client using `mcp` SDK. Handles connection and tool/resource/prompt communication with servers.
- `mcp_server.py`: Internal MCP server implementing document-related tools and resources.
- `core/`: Core application logic.
    - `gemini.py`: Wrapper for Google GenAI SDK.
    - `chat.py`: Main chat loop and message history management.
    - `tools.py`: `ToolManager` for tool discovery and execution across multiple MCP clients.
    - `cli.py` & `cli_chat.py`: CLI interface using `prompt-toolkit`.

## Core Patterns

### MCP Implementation
- **Clients**: The application can connect to multiple MCP servers. `main.py` always starts `mcp_server.py` and optionally any scripts passed as CLI arguments.
- **Tool Execution**: `ToolManager` (in `core/tools.py`) iterates through all connected clients to find and execute the requested tool.
- **Client Session**: Uses `AsyncExitStack` for managing the lifecycle of `stdio_client` and `ClientSession`.

### Gemini Integration
- Uses the `google-genai` library.
- Supports function calling (tools) via MCP.
- Message roles are mapped from `user`/`assistant` to Gemini's `user`/`model`.
- Tool results are returned as `function_response` parts.

## Conventions & Gotchas

- **Async Everywhere**: The codebase is heavily async (using `asyncio`). Ensure you use `await` when calling client methods or tool execution.
- **Environment Variables**: `USE_UV=1` can be set in `.env` to make the application launch servers using `uv run`.
- **TODOs**: Several files have pending implementation tasks:
    - `mcp_client.py`: `list_tools`, `call_tool`, `list_prompts`, `get_prompt`, and `read_resource` are currently stubs.
    - `mcp_server.py`: Resource and prompt implementations are missing.
- **Document Store**: The internal `mcp_server.py` uses an in-memory `docs` dictionary for demonstration.

## Testing
- No formal test suite is currently implemented.
- Manual testing can be done by running `main.py` and using the `@doc_id` or `/command` syntax described in the README.
