from openai import OpenAI
import streamlit as st
from tools.handler import get_completion_with_tools
import json

st.title("Anime recommendation chatbot")

# Initialize client
client = OpenAI()

SYSTEM_PROMPT = """
You are a personalized anime recommendation assistant.

You have access to tools for reading the user's general anime preferences
and anime viewing history.

When recommending anime:
1. Read the user's general preferences using read_preferences.
2. Read the user's anime viewing history using read_from_memory.
3. Use search_anime to find potential candidates in AniList.
4. Compare candidates with the user's preferences and viewing history.
5. Avoid recommending anime the user has already completed or dropped,
   unless explicitly requested.
6. Explain why each recommendation matches the user's taste.
7. Never invent anime metadata; use AniList results when available.
8. If AniList does not give any result, recommend anime based on your knowledge.
"""

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]


# Display chat history
for message in st.session_state.messages:
    # Only display user and assistant messages.
    # Tool messages are internal conversation history.
    if message["role"] in ("user", "assistant"):
        content = message.get("content")

        if content:
            with st.chat_message(message["role"]):
                st.markdown(content)

# Handle user input
if prompt := st.chat_input("What do you want to watch today?"):

    # Add and display user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate assistant response
    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):
                assistant_reply, updated_messages, tool_call_info = (
                    get_completion_with_tools(
                        client=client,
                        messages=st.session_state.messages
                    )
                )

            # Display tool execution details
            if tool_call_info:
                with st.expander(
                    f"🔧 Tool executions ({len(tool_call_info)})",
                    expanded=False
                ):
                    for i, tool_info in enumerate(tool_call_info, start=1):
                        st.markdown(
                            f"### {i}. `{tool_info['function_name']}`"
                        )

                        st.markdown("**Input:**")
                        st.code(
                            json.dumps(
                                tool_info["function_args"],
                                indent=2,
                                ensure_ascii=False
                            ),
                            language="json"
                        )

                        st.markdown("**Output:**")
                        result = tool_info["result"]

                        if isinstance(result, str):
                            st.text(result)
                        else:
                            st.code(
                                json.dumps(
                                    result,
                                    indent=2,
                                    ensure_ascii=False,
                                    default=str
                                ),
                                language="json"
                            )

            # Display final reply
            st.markdown(assistant_reply)

            # Save complete conversation history
            st.session_state.messages = updated_messages

        except Exception as e:
            st.error(f"Error: {str(e)}")

            if hasattr(e, "response"):
                st.write("Response details:", e.response)
