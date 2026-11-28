### `data/`

Stores user-specific information used by the recommendation agent:

- **`preferences.txt`** – Contains the user's general anime preferences, such as preferred genres, themes, art styles, and other personal preferences.
- **`memories.json`** – Stores the user's anime viewing history as a collection of entries. Each entry contains:
  - `time` – Timestamp of when the entry was created.
  - `anime_name` – Title of the anime.
  - `rating` – User's subjective rating: `very negative`, `negative`, `neutral`, `positive`, or `very positive`.
  - `watch_status` – Current viewing status: `watching`, `completed`, or `dropped`.
