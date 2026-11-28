import json
import os

def update_user_preferences(new_information):
    """Updates the user's anime preferences summary in data/preferences.txt."""
    try:
        file_path = os.path.join("data", "preferences.txt")

        # Load existing preferences
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                existing_preferences = f.read().strip()
        else:
            existing_preferences = ""

        # Merge existing preferences with new information
        updated_preferences = existing_preferences + new_information

        # Write the updated summary
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(updated_preferences.strip() + "\n")

        return {
            "status": "success",
            "message": "User preferences updated successfully"
        }

    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to update preferences: {str(e)}"
        }

update_user_preferences_tool_definition = {
    "type": "function",
    "function": {
        "name": "update_user_preferences",
        "description": (
            "Maintains a short summary of the user's general anime preferences "
            "for future personalized recommendations. Call this function when "
            "the user expresses a new, corrected, or clarified preference "
            "regarding anime, including genres, themes, storytelling, characters, "
            "art style, pacing, preferred length, disliked elements, or other "
            "factors influencing what they enjoy watching. The summary is stored "
            "in a TXT file and should remain concise, clear, and useful for "
            "recommendations. Update the existing summary by incorporating new "
            "information while preserving relevant previously stored preferences. "
            "Do not replace the entire summary with only the latest information. "
            "Remove or revise outdated information when the user explicitly "
            "corrects or changes a preference. Distinguish explicit preferences "
            "from uncertain inferences, and do not treat a single anime rating "
            "as proof of a general preference unless the user explicitly states "
            "the connection. Do not invent preferences or store unrelated "
            "information. If new information does not affect the user's general "
            "anime preferences, do not call this function."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "new_information": {
                    "type": "string",
                    "description": (
                        "The new or corrected information about the user's "
                        "anime preferences. Include only information supported "
                        "by the conversation. For example, 'The user enjoys "
                        "psychological thrillers' or 'The user prefers anime "
                        "with fewer than 25 episodes.'"
                    )
                }
            },
            "required": ["new_information"],
            "additionalProperties": False
        }
    },
    "strict": True
}
