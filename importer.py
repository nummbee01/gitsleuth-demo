# Legacy importer kept for the GitSleuth demo

import os


def importer_token():
    return os.environ.get("IMPORTER_SECRET", "")
