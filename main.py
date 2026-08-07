
from src.api import get_github_profile
from src.formatter import display_profile
from src.report import save_json, save_txt
from src.logger import logger


def main():
    logger.info("Program started")

    try:
        username = input("Enter GitHub username: ").strip()

        if not username:
            print("Error: GitHub username cannot be empty.")
            logger.warning("Empty username provided")
            return

        logger.info("Fetching profile: %s", username)

        profile = get_github_profile(username)

        if profile:
            display_profile(profile)

            save_json(profile)
            save_txt(profile)

            logger.info(
                "Profile fetched successfully: %s",
                username,
            )
            logger.info("Reports saved successfully")

        else:
            print("Unable to retrieve GitHub profile.")
            logger.warning(
                "GitHub profile could not be retrieved: %s",
                username,
            )

    except KeyboardInterrupt:
        logger.warning("Program interrupted by user")
        print("\nProgram interrupted.")

    except Exception:
        logger.exception("Unexpected application error")
        print("Error: An unexpected error occurred.")

    finally:
        logger.info("Program finished")


if __name__ == "__main__":
    main()
