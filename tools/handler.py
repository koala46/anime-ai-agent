"""
Tool handler for the Streamlit LLM chat application.

To add a new tool:
1. Create a new Python file in the tools directory with your function
2. Define the function and its tool_definition dictionary (following OpenAI's schema)
3. Import the function and tool_definition in this file
4. Add the function to FUNCTION_REGISTRY
5. Add the tool_definition to TOOLS list
"""
import json
from .write_to_memory import write_to_memory, write_to_memory_tool_definition
from .read_from_memory import read_from_memory, read_from_memory_tool_definition
from .user_preferences import update_user_preferences, update_user_preferences_tool_definition
from .read_preferences import read_preferences, read_preferences_tool_definition
from .anilist import search_anime, search_anime_tool_definition

# Function registry - add new functions here
FUNCTION_REGISTRY = {
    "read_preferences": read_preferences,
    "read_from_memory": read_from_memory,
    "write_to_memory": write_to_memory,
    "update_user_preferences": update_user_preferences,
    "search_anime": search_anime
}

# Tool definitions - add new tool definitions here
TOOLS = [
    read_preferences_tool_definition,
    read_from_memory_tool_definition,
    write_to_memory_tool_definition,
    update_user_preferences_tool_definition,
    search_anime_tool_definition
]


def process_tool_calls(response):
    """Extract all function calls from the API response."""
    message = response.choices[0].message

    if not message.tool_calls:
        return None

    tool_calls = []

    for tool_call in message.tool_calls:
        tool_calls.append({
            "id": tool_call.id,
            "function_name": tool_call.function.name,
            "function_args": json.loads(
                tool_call.function.arguments
            )
        })

    return tool_calls


def execute_function(function_name, function_args):
    """
    Execute a function from the registry with the given arguments.
    """
    if function_name in FUNCTION_REGISTRY:
        return FUNCTION_REGISTRY[function_name](**function_args)
    else:
        return {"error": f"Unknown function: {function_name}"}


def get_completion_with_tools(client, messages, max_rounds=10):
    """
    Get a completion from the model, executing tool calls
    until the model returns a final response or max_rounds is reached.

    Returns:
        tuple: (response_content, updated_messages, tool_call_info)
    """
    updated_messages = messages.copy()
    all_tool_call_info = []

    for _ in range(max_rounds):
        # Request a response, allowing the model to use tools.
        response = client.chat.completions.create(
            model="gpt-4.1",
            messages=updated_messages,
            tools=TOOLS
        )

        assistant_message = response.choices[0].message

        # If the model doesn't request any tools, return its response.
        if not assistant_message.tool_calls:
            final_content = assistant_message.content or ""

            updated_messages.append({
                "role": "assistant",
                "content": final_content
            })

            return final_content, updated_messages, all_tool_call_info

        # Preserve the complete assistant message, including all tool calls.
        updated_messages.append(
            assistant_message.model_dump(exclude_none=True)
        )

        # Execute every tool requested in this response.
        for tool_call in assistant_message.tool_calls:
            function_name = tool_call.function.name

            try:
                function_args = json.loads(
                    tool_call.function.arguments
                )

                result = execute_function(
                    function_name,
                    function_args
                )

            except Exception as e:
                function_args = {}
                result = {
                    "error": f"Tool execution failed: {str(e)}"
                }

            all_tool_call_info.append({
                "id": tool_call.id,
                "function_name": function_name,
                "function_args": function_args,
                "result": result
            })

            # Return a result for each tool call.
            updated_messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result, ensure_ascii=False)
            })

    # Avoid an infinite loop if the model keeps requesting tools.
    limit_message = (
    "I couldn't complete the request within the tool execution limit."
    )

    updated_messages.append({
        "role": "assistant",
        "content": limit_message
    })

    return limit_message, updated_messages, all_tool_call_info


"""def get_completion_with_tools(client, messages):
    
    Get a completion from the model, handling tool calls if necessary.
    
    Args:
        client: OpenAI client instance
        messages: List of message dictionaries with role and content
        
    Returns:
        tuple: (response_content, updated_messages)
    
    # Step 1: Initial request with tools
    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=messages,
        tools=TOOLS
    )
    
    # Step 2: Check for function calls
    tool_call = process_tool_calls(response)
    tool_call_info = None
    if not tool_call:
        # No tool call, return regular response
        return response.choices[0].message.content, messages + [{"role": "assistant", "content": response.choices[0].message.content}], tool_call_info
    
    # Step 3: Execute function
    function_name = tool_call["function_name"]
    function_args = tool_call["function_args"]
    result = execute_function(function_name, function_args)
    tool_call_info = {
        "id": tool_call["id"],
        "function_name": function_name,
        "function_args": function_args,
        "result": result
    }
    
    # Step 4: Build updated messages with tool call and result
    updated_messages = messages.copy()
    
    # Add the assistant's message with tool call
    assistant_message = response.choices[0].message
    updated_messages.append({
        "role": "assistant",
        "content": assistant_message.content,
        "tool_calls": [{
            "id": tool_call["id"],
            "type": "function",
            "function": {
                "name": function_name,
                "arguments": json.dumps(function_args)
            }
        }]
    })
    
    # Add the tool result
    updated_messages.append({
        "role": "tool",
        "tool_call_id": tool_call["id"],
        "content": json.dumps(result)
    })
    
    # Step 5: Get final response
    final_response = client.chat.completions.create(
        model="gpt-4.1",
        messages=updated_messages
    )
    
    final_content = final_response.choices[0].message.content
    updated_messages.append({"role": "assistant", "content": final_content})
    
    return final_content, updated_messages, tool_call_info"""
