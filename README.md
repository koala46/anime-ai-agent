## AI-Powered Anime Recommendation Agent
An AI-powered chatbot that provides personalized anime recommendations based on user preferences, viewing history, and ratings. Users can describe the type of anime they are looking for in natural language, and the agent searches for titles that match their interests.

The agent uses tools to retrieve user preferences and viewing history, as well as search for anime on AniList. It compares potential recommendations against the user's interests and avoids suggesting titles they have already completed or dropped, unless explicitly requested. Each recommendation includes an explanation of why the anime matches the user's preferences.

Anime titles and descriptions are retrieved from AniList to reduce hallucinations and improve the accuracy of recommendations. If no suitable results are found, the agent can fall back to its own knowledge.

## Features

Personalized recommendations based on stored preferences, watched anime, and ratings.

Natural-language chat interface built with Streamlit.

Integration with AniList for retrieving anime information.

Conversation history maintained throughout the active session.

Tool execution details available in the interface for debugging and transparency.

Error handling for failed requests or tool executions.

## Project structure

/data – Contains user preferences, watched anime titles, and ratings. The files currently contain sample data for testing.

/tools – Contains tool definitions and the handler responsible for executing tool calls.

main.py – The main application entry point. It initializes the OpenAI client, manages the chat interface and session state, and coordinates recommendation generation.

## Running the application

Install the required dependencies and configure your OpenAI API key, then start the application with:

streamlit run main.py

The application will open in a browser, where users can interact with the recommendation agent through the chat interface.
