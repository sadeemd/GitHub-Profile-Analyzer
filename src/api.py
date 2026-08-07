import logging

import requests


logger = logging.getLogger(__name__)


def get_github_profile(username):
    """
    Retrieve a GitHub profile using the GitHub REST API.

    Returns:
        dict | None: GitHub profile data or None if the request fails.
    """

    if not username:
        logger.warning("Empty GitHub username received")
        return None

    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(
            url,
            timeout=10,
            headers={
                "Accept": "application/vnd.github+json"
            },
        )

        response.raise_for_status()

        profile = response.json()

        if not isinstance(profile, dict):
            logger.error("Invalid response format from GitHub API")
            return None

        logger.info(
            "GitHub profile retrieved successfully: %s",
            username,
        )

        return profile

    except requests.exceptions.Timeout:
        logger.error(
            "GitHub API request timed out: %s",
            username,
        )

    except requests.exceptions.ConnectionError:
        logger.error(
            "Unable to connect to GitHub API"
        )

    except requests.exceptions.HTTPError as error:
        status_code = (
            error.response.status_code
            if error.response is not None
            else "unknown"
        )

        if status_code == 404:
            logger.warning(
                "GitHub user not found: %s",
                username,
            )
        elif status_code == 403:
            logger.warning(
                "GitHub API rate limit or access restriction"
            )
        else:
            logger.error(
                "GitHub API HTTP error: %s",
                error,
            )

    except requests.exceptions.JSONDecodeError:
        logger.error(
            "GitHub API returned invalid JSON"
        )

    except requests.exceptions.RequestException as error:
        logger.error(
            "GitHub API request failed: %s",
            error,
        )

    return None
