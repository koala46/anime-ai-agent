import requests

ANILIST_API_URL = "https://graphql.anilist.co"


def search_anime(search, genres, min_score, max_episodes, limit):
    """
    Search AniList for anime matching the provided criteria.

    Args:
        search: Optional anime title or title fragment.
        genres: Optional list of genres, e.g. ["Psychological", "Thriller"].
        min_score: Optional minimum AniList score (0-100).
        max_episodes: Optional maximum number of episodes.
        limit: Maximum number of results to return.

    Returns:
        A dictionary containing matching anime or an error.
    """

def search_anime(search, genres, min_score, max_episodes, limit):
    limit = max(1, min(int(limit), 10))

    filters = [
    "type: ANIME",
    "isAdult: false",
    "sort: [POPULARITY_DESC, SCORE_DESC]",
    ]

    if search:
        filters.append("search: $search")

    if genres:
        filters.append("genre_in: $genres")

    if min_score is not None:
        filters.append("averageScore_greater: $minScore")

    if max_episodes is not None:
        filters.append("episodes_lesser: $maxEpisodes")
    
    variables = {
    "page": 1,
    "perPage": limit,
    }

    if search:
        variables["search"] = search

    if genres:
        variables["genres"] = genres

    if min_score is not None:
        variables["minScore"] = min_score

    if max_episodes is not None:
        variables["maxEpisodes"] = max_episodes

    variable_definitions = [
        "$page: Int!",
        "$perPage: Int!",
    ]

    if search:
        variable_definitions.append("$search: String")

    if genres:
        variable_definitions.append("$genres: [String]")

    if min_score is not None:
        variable_definitions.append("$minScore: Int")

    if max_episodes is not None:
        variable_definitions.append("$maxEpisodes: Int")

    query = f"""
    query ({", ".join(variable_definitions)}) {{
        Page(page: $page, perPage: $perPage) {{
            media(
                {", ".join(filters)}
            ) {{
                id
                title {{ romaji english native }}
                description(asHtml: false)
                genres
                episodes
                averageScore
                seasonYear
                format
                status
                siteUrl
            }}
        }}
    }}
    """

    try:
        response = requests.post(
            ANILIST_API_URL,
            json={"query": query, "variables": variables},
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            timeout=15,
        )

        # Read the response BEFORE raising an HTTP error.
        try:
            payload = response.json()
        except ValueError:
            return {
                "status": "error",
                "message": "AniList returned a non-JSON response.",
                "http_status": response.status_code,
                "details": response.text[:2000],
            }

        # Return the actual GraphQL error, if present.
        if response.status_code >= 400 or payload.get("errors"):
            return {
                "status": "error",
                "message": f"AniList returned HTTP {response.status_code}.",
                "details": payload.get("errors", payload),
            }

        anime_list = payload.get("data", {}).get("Page", {}).get("media", [])
        results = []

        for anime in anime_list:
            results.append({
                "id": anime["id"],
                "title": anime["title"]["english"] or anime["title"]["romaji"],
                "title_romaji": anime["title"]["romaji"],
                "title_native": anime["title"]["native"],
                "description": anime["description"],
                "genres": anime["genres"],
                "episodes": anime["episodes"],
                "score": anime["averageScore"],
                "year": anime["seasonYear"],
                "format": anime["format"],
                "status": anime["status"],
                "url": anime["siteUrl"],
            })

        return {
            "status": "success",
            "count": len(results),
            "results": results,
        }

    except requests.exceptions.Timeout:
        return {
            "status": "error",
            "message": "AniList API request timed out.",
        }
    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "message": f"Failed to connect to AniList: {e}",
        }
    except (KeyError, TypeError) as e:
        return {
            "status": "error",
            "message": f"Failed to process AniList response: {e}",
        }


search_anime_tool_definition = {
    "type": "function",
    "function": {
        "name": "search_anime",
        "description": (
            "Searches the AniList database for anime using an optional title "
            "query and filters. Call this tool when you need real anime data "
            "to find candidates for recommendations or verify anime details. "
            "You can filter by genres, minimum AniList score, and maximum "
            "episode count. The search parameter matches anime titles; it "
            "does not perform semantic searches of plot descriptions. "
            "If the user describes a story or mood rather than naming a title, "
            "use relevant genre filters or search for suitable titles based "
            "on the user's preferences. Use the returned descriptions, genres, "
            "scores, and episode counts to evaluate candidates. AniList scores "
            "range from 0 to 100. A missing score or episode count means the "
            "information is unavailable, not zero. This tool excludes entries "
            "marked as adult content. Do not assume the user will enjoy an "
            "anime solely because it is popular or highly rated."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "search": {
                    "type": ["string", "null"],
                    "description": (
                        "Optional anime title or title fragment. Use null "
                        "when searching by filters without a title."
                    )
                },
                "genres": {
                    "type": ["array", "null"],
                    "items": {
                        "type": "string"
                    },
                    "description": (
                        "Optional list of AniList genre names, such as "
                        "Psychological, Thriller, Mystery, or Sci-Fi. "
                        "Use null if no genre filter is needed."
                    )
                },
                "min_score": {
                    "type": ["integer", "null"],
                    "description": (
                        "Optional minimum AniList average score from 0 to 100. "
                        "Use null if no score filter is needed."
                    )
                },
                "max_episodes": {
                    "type": ["integer", "null"],
                    "description": (
                        "Optional maximum episode count. Use null if there "
                        "is no episode limit."
                    )
                },
                "limit": {
                    "type": "integer",
                    "description": (
                        "Maximum number of results to return, from 1 to 10. "
                        "Use 5 unless another number is more appropriate."
                    )
                }
            },
            "required": [
                "search",
                "genres",
                "min_score",
                "max_episodes",
                "limit"
            ],
            "additionalProperties": False
        },
        "strict": True
    }
}