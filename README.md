## AI-Powered Anime Recommendation Agent
An AI-powered anime recommendation agent that maintains a user profile containing general preferences, watched anime titles, and ratings. Based on this information and a given description, the agent recommends anime that match the user’s interests. To minimize hallucinations, all anime titles and descriptions are sourced directly from AniList (anilist.com).

## Project structure:

/data – Contains user preferences, watched anime titles, and ratings. The files currently contain sample data for testing purposes.

/tools – Contains tool definitions and a handler that enables the agent to use them.

main.py – The main entry point for running the agent.
