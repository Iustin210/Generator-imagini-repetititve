# takes all .py files and uses them to build the program. This is where the main logic is handled

from template_manager import BASE_DIR, get_templates, load_template
from data_manager import load_data, validate_data
from renderer import render_image

OUTPUT_DIR = BASE_DIR / "generated"

def main():
    templates = get_templates()

    if not templates:
        print(f"Nu exista template-uri disponibile.")
        return
    
    print(f"Alege un template:\n")
    for index, name in enumerate(templates, start=1):
        print(f"{index}. {name}")

    alegereTemplate = int(input(f"\nSelecteaza template-ul: "))
    if alegereTemplate < 1 or alegereTemplate > len(templates):
        print(f"Optiunea aleasa nu exista.")
        return

    template_name = templates[alegereTemplate - 1] # we chose to start from 1. when we enumerated the available templates
    config, image_paths, csv_path = load_template(template_name)

    csvHeaders, csvData = load_data(csv_path)
    validate_data(csvHeaders, config)

    note_part = []
    if template_name == "diploma":
        note_part = sorted(set(float(row["NOTA"]) for row in csvData), reverse=True)

    for index, row in enumerate(csvData, start=1):
        output_path = OUTPUT_DIR / f"{template_name}{index}.png"
        if template_name == "diploma":
            loc = note_part.index(float(row["NOTA"])) + 1
            if loc <= 3:
                image_path = image_paths[loc - 1]
            else:
                image_path = image_paths[-1]
        else:
            image_path = image_paths[0]
        render_image(image_path, config, row, output_path)

    print(f"S-au generat {len(csvData)} imagini de tip {config["name"]}.")
    print(f"Locatie: {OUTPUT_DIR}\n")

main()