# Fake export service client for the GitSleuth demo

import os


def export_url():
    api_key = os.environ.get("EXPORT_API_KEY", "")
    return f"https://export.example.test?key={api_key}"
