# This module only handles the loading of templates and their associated data files.

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent 
# this line sets the BASE_DIR variable to the directory where the current script (template_manager.py) is located, by using __file__
# The resolve() method returns the absolute path, and parent gives us the directory containing template_manager.py
# BASE_DIR would be: /Users/iustin210/Desktop/Proiect IP

TEMPLATES_DIR = BASE_DIR / "templates" 
# this line simply appends the "templates" directory to the BASE_DIR path
# TEMPLATES_DIR would be: /Users/iustin210/Desktop/Proiect IP/templates

def get_templates():
    templates = []

    for folder in TEMPLATES_DIR.iterdir():
        if folder.is_dir() and (folder / "template.json").exists():
            templates.append(folder.name)

    return sorted(templates)
# returns a list with the name of available templates to choose from


def load_template(template_name):
    folder = TEMPLATES_DIR / template_name

    config_path = folder / "template.json"

    with open(config_path, "r", encoding="utf-8") as file:
        config = json.load(file)

        if isinstance(config["image"], list):
            image_paths = [folder / image for image in config["image"]] # helps us access multiple image files associated with the template
        else:
            image_paths = [folder / config["image"]] # if we have just one image we will use that one

        csv_path = folder / config["data"] # helps us access the CSV file associated with the template

    for path in image_paths:
        if not path.is_file():
            raise FileNotFoundError(path)

    if not csv_path.is_file():
        raise FileNotFoundError(csv_path)

    return config, image_paths, csv_path
# returns a dictionary with JSON data, the relative path for the chosen template .img file
# and the relative path of the chosen template CSV file