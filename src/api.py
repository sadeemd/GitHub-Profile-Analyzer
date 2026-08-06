import requests


def get_github_profile(username):
    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(url, timeout=10)

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        print("Request timed out.")

    except requests.exceptions.ConnectionError:
        print("Connection error.")

    except requests.exceptions.HTTPError:
        print("GitHub user not found.")

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

    return None