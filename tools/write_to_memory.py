import json
from datetime import datetime
import os

def write_to_memory(anime_name, rating, watch_status):
    """Stores a memory string with timestamp in memories.json file."""
    try:
        file_path = "data/memories.json"
        # Load existing memories
        memories = []
        if os.path.exists(file_path):
            with open(file_path, 'r') as f:
                try:
                    ## YOUR SOLUTION HERE ##
                    memories = json.load(f)
                except json.JSONDecodeError:
                    # If file is empty or invalid JSON, start with empty list
                    memories = []
        
        # Create new memory entry
        memory_entry = {
            "time": datetime.now().isoformat(),
            "anime_name": anime_name,
            "rating": rating,
            "watch_status" : watch_status
        }
        
        # Append new memory
        ## YOUR SOLUTION HERE ##
        memories.append(memory_entry)
        
        # Write back to file
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'w') as f:
            json.dump(memories, f, indent=2)
            
        return {"status": "success", "message": "Memory stored successfully"}
        
    except Exception as e:
        return {"status": "error", "message": f"Failed to store memory: {str(e)}"}

write_to_memory_tool_definition = {
    "type": "function",
    "function": {
        "name": "write_to_memory",
        "description": (
            "Stores or updates the user's anime viewing history and opinions "
            "for future personalized recommendations. Call this function when "
            "the user provides new information about an anime they have watched, "
            "are watching, or have dropped, or corrects previously stored "
            "information. Record only information supported by the conversation. "
            "If the user mentions watching an anime without expressing an opinion, "
            "set rating to null. Use 'neutral' only when the user expresses a "
            "genuinely neutral opinion. Do not assign a rating based solely on "
            "the anime's popularity or general reputation. If the user mentions "
            "multiple anime, call this function separately for each title."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "anime_name": {
                    "type": "string",
                    "description": (
                        "The anime title as identified from the conversation. "
                        "Use the most recognizable official title when possible. "
                        "Do not guess if the title is ambiguous."
                    )
                },
                "rating": {
                    "type": ["string", "null"],
                    "enum": [
                        "very_negative",
                        "negative",
                        "neutral",
                        "positive",
                        "very_positive",
                        None
                    ],
                    "description": (
                        "The user's expressed overall opinion of the anime. "
                        "Use very_negative for strong dislike, negative for "
                        "dislike, neutral for a genuinely mixed or neutral "
                        "opinion, positive for liking it, and very_positive "
                        "for strong enjoyment. Use null if the user has not "
                        "expressed an opinion. Do not infer an opinion from "
                        "the user's decision to watch an anime."
                    )
                },
                "watch_status": {
                    "type": "string",
                    "enum": [
                        "watching",
                        "completed",
                        "dropped"
                    ],
                    "description": (
                        "The user's viewing status. Use completed when the "
                        "user says they finished the anime, dropped when they "
                        "say they stopped watching it without finishing, and "
                        "watching when they indicate they are currently "
                        "watching it. Do not assume completion."
                    )
                }
            },
            "required": [
                "anime_name",
                "rating",
                "watch_status"
            ],
            "additionalProperties": False
        },
        "strict": True
    }
}
