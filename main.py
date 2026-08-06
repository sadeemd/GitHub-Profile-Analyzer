from src.api import get_github_profile
from src.formatter import display_profile
from src.report import save_json, save_txt
from src.logger import logger


def main():
    logger.info("Program started")

    username = input("Enter GitHub username: ").strip()

    logger.info(f"Fetching profile: {username}")

    profile = get_github_profile(username)

    if profile:
        display_profile(profile)
        save_json(profile)
        save_txt(profile)

        logger.info("Profile fetched successfully")
        logger.info("Reports saved successfully")
    else:
        print("User not found.")
        logger.warning("GitHub user not found")

    logger.info("Program finished")


if __name__ == "__main__":
    main()