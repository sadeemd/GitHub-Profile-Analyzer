def display_profile(profile):
    """Display GitHub profile information."""

    print("\n=== GitHub Profile ===")
    print(f"Username       : {profile['login']}")
    print(f"Name           : {profile['name']}")
    print(f"Public Repos   : {profile['public_repos']}")
    print(f"Followers      : {profile['followers']}")
    print(f"Following      : {profile['following']}")
    print(f"Account Created: {profile['created_at']}")