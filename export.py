# Write a small JSON summary, used by the demo only

import json


def export_notes(notes):
    return json.dumps({"notes": notes}, indent=2)
