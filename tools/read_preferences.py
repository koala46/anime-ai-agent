import os


def read_preferences():
    """Read the user's general anime preferences from a TXT file."""
    try:
        file_path = os.path.join("data", "preferences.txt")

        if not os.path.exists(file_path):
            return {
                "status": "success",
                "preferences": "No preferences stored yet."
            }

        with open(file_path, "r", encoding="utf-8") as f:
            preferences = f.read().strip()

        if not preferences:
            preferences = "No preferences stored yet."

        return {
            "status": "success",
            "preferences": preferences
        }

    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to retrieve preferences: {str(e)}"
        }


read_preferences_tool_definition = {
    "type": "function",
    "function": {
        "name": "read_preferences",
        "description": (
            "Reads the user's general anime preferences from data/preferences.txt. "
            "You MUST call this tool before generating personalized anime "
            "recommendations or evaluating which anime the user would enjoy. "
            "Use the returned preferences to guide your recommendations, including "
            "genres, themes, characters, storytelling, pacing, and disliked elements. "
            "Consider both positive and negative preferences. Do not ignore stored "
            "preferences in favor of popularity alone. This tool retrieves general "
            "preferences, not individual anime ratings or viewing history."
        ),
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False
        },
        "strict": True
    }
}