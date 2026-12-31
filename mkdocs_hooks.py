import json
from pathlib import Path

from mkdocs.plugins import event_priority


@event_priority(-100)
def on_post_build(config):
    # Keep the generated search index readable by line-based secret scanners.
    index_path = Path(config["site_dir"]) / "search" / "search_index.json"
    index = json.loads(index_path.read_text(encoding="utf-8"))
    index_path.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
