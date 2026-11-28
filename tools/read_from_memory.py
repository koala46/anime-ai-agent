import json
import os


def read_from_memory():
    """Returns all stored memories as a concatenated string."""
    try:
        file_path = "data/memories.json"
        
        # Load existing memories
        memories = []
        if os.path.exists(file_path):
            with open(file_path, 'r') as f:
                try:
                    memories = json.load(f)
                except json.JSONDecodeError:
                    return {"status": "error", "message": "Failed to parse memories file"}
        
        # If no memories exist
        if not memories:
            return {"status": "success", "memories": "No memories stored yet."}
            
        # Concatenate all memories with timestamps
        memory_strings = []
        for entry in memories:
          memory_strings.append(f"{entry['time']}: {entry['anime_name']}, rating: {entry['rating']}, watch status: {entry['watch_status']}")
            
        all_memories = "\n".join(memory_strings) ## YOUR SOLUTION HERE ##
        return {"status": "success", "memories": all_memories}
        
    except Exception as e:
        return {"status": "error", "message": f"Failed to retrieve memories: {str(e)}"}

read_from_memory_tool_definition = {
    "type": "function",
    "function": {
        "name": "read_from_memory",
        "description": (
    "Retrieves the user's anime viewing history, including anime titles, "
    "ratings, viewing statuses, and timestamps. Call this function when "
    "generating personalized anime recommendations, checking whether the "
    "user has already watched an anime, or determining which anime the user "
    "liked, disliked, or dropped. Use this information to avoid recommending "
    "anime the user has already completed or dropped, and to identify patterns "
    "in their ratings that may help predict what they would enjoy. Do not "
    "assume the user liked or disliked an anime if no rating is recorded. "
    "This tool retrieves individual anime records, not the user's general "
    "preferences."
    ),
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    "strict": True
}
