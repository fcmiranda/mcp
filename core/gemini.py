from google import genai
from google.genai import types


class Gemini:
    def __init__(self, model: str, api_key: str):
        self.client = genai.Client(api_key=api_key)
        self.model = model

    def add_user_message(self, messages: list, message):
        """Add a user message to the conversation history."""
        if isinstance(message, types.GenerateContentResponse):
            # Extract text from Gemini response
            content = self.text_from_message(message)
        elif isinstance(message, str):
            content = message
        elif isinstance(message, list):
            # Already formatted content
            messages.append({"role": "user", "parts": message})
            return
        else:
            content = str(message)
        
        messages.append({"role": "user", "parts": [{"text": content}]})

    def add_assistant_message(self, messages: list, message):
        """Add an assistant message to the conversation history."""
        if isinstance(message, types.GenerateContentResponse):
            # Store the raw parts from the response
            parts = []
            for candidate in message.candidates:
                for part in candidate.content.parts:
                    if part.text:
                        parts.append({"text": part.text})
                    elif part.function_call:
                        parts.append({
                            "function_call": {
                                "name": part.function_call.name,
                                "args": dict(part.function_call.args) if part.function_call.args else {}
                            }
                        })
            messages.append({"role": "model", "parts": parts})
        elif isinstance(message, str):
            messages.append({"role": "model", "parts": [{"text": message}]})
        else:
            messages.append({"role": "model", "parts": [{"text": str(message)}]})

    def text_from_message(self, message: types.GenerateContentResponse) -> str:
        """Extract text content from a Gemini response."""
        texts = []
        for candidate in message.candidates:
            for part in candidate.content.parts:
                if part.text:
                    texts.append(part.text)
        return "\n".join(texts)

    def has_tool_calls(self, message: types.GenerateContentResponse) -> bool:
        """Check if the response contains function calls."""
        for candidate in message.candidates:
            for part in candidate.content.parts:
                if part.function_call:
                    return True
        return False

    def get_tool_calls(self, message: types.GenerateContentResponse) -> list:
        """Extract function calls from the response."""
        tool_calls = []
        for candidate in message.candidates:
            for part in candidate.content.parts:
                if part.function_call:
                    tool_calls.append({
                        "id": f"{part.function_call.name}_{len(tool_calls)}",
                        "name": part.function_call.name,
                        "args": dict(part.function_call.args) if part.function_call.args else {}
                    })
        return tool_calls

    def chat(
        self,
        messages,
        system=None,
        temperature=1.0,
        tools=None,
        **kwargs
    ) -> types.GenerateContentResponse:
        """Send a chat request to Gemini."""
        # Convert messages to Gemini format
        contents = []
        for msg in messages:
            role = msg.get("role", "user")
            # Map roles to Gemini format
            if role == "assistant":
                role = "model"
            
            parts = msg.get("parts", [])
            if not parts and "content" in msg:
                # Handle simple string content
                content = msg["content"]
                if isinstance(content, str):
                    parts = [{"text": content}]
                elif isinstance(content, list):
                    parts = []
                    for item in content:
                        if isinstance(item, dict):
                            if item.get("type") == "text":
                                parts.append({"text": item.get("text", "")})
                            elif item.get("type") == "tool_result":
                                # Handle tool results
                                parts.append({
                                    "function_response": {
                                        "name": item.get("name", "unknown"),
                                        "response": {"result": item.get("content", "")}
                                    }
                                })
                        elif isinstance(item, str):
                            parts.append({"text": item})
            
            contents.append(types.Content(role=role, parts=parts))

        # Build generation config
        config = types.GenerateContentConfig(
            temperature=temperature,
        )
        
        if system:
            config.system_instruction = system

        # Convert tools to Gemini format
        if tools:
            gemini_tools = []
            for tool in tools:
                func_decl = types.FunctionDeclaration(
                    name=tool["name"],
                    description=tool.get("description", ""),
                    parameters=tool.get("input_schema", {})
                )
                gemini_tools.append(types.Tool(function_declarations=[func_decl]))
            config.tools = gemini_tools

        response = self.client.models.generate_content(
            model=self.model,
            contents=contents,
            config=config,
        )
        
        return response
