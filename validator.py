VALID_PLATFORMS = {
    "instagram",
    "linkedin",
    "email"
}

MAX_LENGTHS = {
    "instagram": 280,
    "linkedin": 1500,
    "email": 5000
}


def validate_platform(platform):

    return platform.lower() in VALID_PLATFORMS


def validate_output(marketing_copy, platform):

    if not marketing_copy.body:
        return False

    if len(marketing_copy.body) > MAX_LENGTHS.get(platform, 5000):
        return False

    return True