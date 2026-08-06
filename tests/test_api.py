from src.api import get_github_profile


def test_valid_user():
    profile = get_github_profile("octocat")

    assert profile is not None
    assert profile["login"] == "octocat"


def test_invalid_user():
    profile = get_github_profile("this_user_does_not_exist_123456789")

    assert profile is None