### `tools/`

Contains the tools available to the AI agent, along with `handler.py`, which defines how the tools are exposed to the agent and handles their execution.

- **`handler.py`** – Manages tool definitions and execution, allowing the agent to interact with the available tools.

- **`anilist.py`** – Retrieves anime information from [AniList](https://anilist.co/). It can:
  - Search for information about a specific anime title.
  - Find top-rated anime within a selected category, using specified filters.

- **`write_to_memory.py`** – Stores information about anime the user has watched, is watching, or has dropped, including their ratings and opinions.

- **`read_from_memory.py`** – Retrieves entries from the user's anime viewing history stored in `memories.json`.

- **`user_preferences.py`** – Summarizes the user's general anime preferences and saves the resulting summary to `preferences.txt`.

- **`read_preferences.py`** – Reads the user's general preferences from `preferences.txt`, allowing the agent to take them into account when generating recommendations.
