import json
import os
import sys
import argparse
from pathlib import Path


allowed_names = ["Organization", "HiringPath", "Keyword"]


def settings_path():
    folder = os.environ.get("JOBS_DATA_DIR")
    if not folder:
        sys.exit("JOBS_DATA_DIR cannot be found.")
    return Path(folder) / "settings.json"

def load_settings():
    path = settings_path()
    if not path.exists():
        return {"usajobs": {}}
    return json.loads(path.read_text())

def save_settings(settings):
    path = settings_path()
    path.write_text(json.dumps(settings, indent=2))


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    
    commands.add_parser("settings")

    set_cmd = commands.add_parser("set")
    set_cmd.add_argument("name", choices=allowed_names)
    set_cmd.add_argument("value")

    unset_cmd = commands.add_parser("unset")
    unset_cmd.add_argument("name", choices=allowed_names)

    args = parser.parse_args()

    if args.command == "settings":
        print(load_settings())
    elif args.command == "set":
        settings = load_settings()
        settings["usajobs"][args.name] = args.value
        save_settings(settings)
    elif args.command == "unset":
        settings = load_settings()
        settings["usajobs"].pop(args.name, None)
        save_settings(settings)




if __name__ == "__main__":
    main()