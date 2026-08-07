import json
import logging
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"

REPORTS_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

logger = logging.getLogger("github_profile_analyzer")


def save_json(profile):
    """
    Save GitHub profile as a JSON file.

    Returns:
        Path: Path to the generated JSON report.
    """

    if not isinstance(profile, dict):
        raise ValueError(
            "Profile data must be a dictionary."
        )

    username = profile.get("login")

    if not username:
        raise ValueError(
            "GitHub profile does not contain a username."
        )

    file_path = (
        REPORTS_DIR
        / f"{username}_profile.json"
    )

    try:
        with file_path.open(
            "w",
            encoding="utf-8",
        ) as file:
            json.dump(
                profile,
                file,
                indent=4,
                ensure_ascii=False,
            )

    except PermissionError as error:
        logger.error(
            "Permission denied while saving JSON report: %s",
            file_path,
        )
        raise PermissionError(
            f"Permission denied: {file_path}"
        ) from error

    except OSError as error:
        logger.error(
            "Failed to save JSON report: %s",
            error,
        )
        raise OSError(
            f"Unable to save JSON report: {error}"
        ) from error

    logger.info(
        "JSON report saved: %s",
        file_path,
    )

    print(f"JSON report saved: {file_path}")

    return file_path


def save_txt(profile):
    """
    Save GitHub profile as a TXT file.

    Returns:
        Path: Path to the generated TXT report.
    """

    if not isinstance(profile, dict):
        raise ValueError(
            "Profile data must be a dictionary."
        )

    username = profile.get("login")

    if not username:
        raise ValueError(
            "GitHub profile does not contain a username."
        )

    file_path = (
        REPORTS_DIR
        / f"{username}_profile.txt"
    )

    try:
        with file_path.open(
            "w",
            encoding="utf-8",
        ) as file:
            file.write(
                "=== GitHub Profile ===\n\n"
            )

            file.write(
                f"Username       : "
                f"{profile.get('login', 'N/A')}\n"
            )

            file.write(
                f"Name           : "
                f"{profile.get('name') or 'N/A'}\n"
            )

            file.write(
                f"Public Repos   : "
                f"{profile.get('public_repos', 0)}\n"
            )

            file.write(
                f"Followers      : "
                f"{profile.get('followers', 0)}\n"
            )

            file.write(
                f"Following      : "
                f"{profile.get('following', 0)}\n"
            )

            file.write(
                f"Account Created: "
                f"{profile.get('created_at', 'N/A')}\n"
            )

    except PermissionError as error:
        logger.error(
            "Permission denied while saving TXT report: %s",
            file_path,
        )
        raise PermissionError(
            f"Permission denied: {file_path}"
        ) from error

    except OSError as error:
        logger.error(
            "Failed to save TXT report: %s",
            error,
        )
        raise OSError(
            f"Unable to save TXT report: {error}"
        ) from error

    logger.info(
        "TXT report saved: %s",
        file_path,
    )

    print(f"TXT report saved: {file_path}")

    return file_path
