# Check that required settings exist before running


def has_setting(settings, name):
    return bool(settings.get(name))
