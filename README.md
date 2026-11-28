# Anime Recommendation AI Agent

A personalized AI-powered anime recommendation chatbot built with Python, Streamlit, and the OpenAI API. The agent uses user preferences, viewing history, and ratings to recommend anime that match the user's interests.

Users can describe what they want to watch in natural language, and the agent searches for suitable titles using AniList data.

## Features

- Personalized recommendations based on user preferences, watched anime, and ratings.
- Natural-language chat interface built with Streamlit.
- Integration with AniList to retrieve anime titles and descriptions.
- Avoids recommending anime the user has already completed or dropped, unless explicitly requested.
- Explains why each recommended anime matches the user's preferences.
- Maintains conversation history throughout the active session.
- Displays tool calls, including inputs and outputs, for debugging and transparency.
- Includes error handling for failed requests.

## Project structure

```text
.
├── main.py           # Main application and Streamlit interface
├── data/             # User preferences, viewing history, and ratings
└── tools/            # Tool definitions and execution handler
```

The `data/` directory currently contains sample data for testing purposes.

## How it works

1. The user enters a request describing the type of anime they want to watch.
2. The agent reads the user's general preferences and viewing history using its available tools.
3. It searches AniList for potential anime candidates.
4. It compares the results with the user's preferences and viewing history.
5. It recommends suitable titles and explains why they match the user's interests.

Anime titles and descriptions are retrieved from AniList to reduce hallucinations. If no suitable results are found, the agent can fall back to its own knowledge.

## Getting started

### Prerequisites

- Python
- An OpenAI API key
- The required Python dependencies

### Installation

Clone the repository and navigate to the project directory.

Install the dependencies:

```bash
pip install openai streamlit
```

Configure your OpenAI API key as an environment variable.

On Windows (PowerShell):

```powershell
$env:OPENAI_API_KEY="your-api-key"
```

On macOS or Linux:

```bash
export OPENAI_API_KEY="your-api-key"
```

### Run the application

```bash
streamlit run main.py
```

The Streamlit interface will open in your browser. You can then start chatting with the recommendation agent.

## Technologies

- Python
- Streamlit
- OpenAI API
- AniList API
- Tool calling for retrieving user data and searching anime

## Development status

The project is currently under development. User preferences and viewing history are stored in local files containing sample data. The application is designed to support more personalized recommendations as the user data and available tools evolve.
