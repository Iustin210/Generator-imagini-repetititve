# this is the code that handles the actual writing on the images

from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

def render_image(image_path, config, row, output_path):
    image = Image.open(image_path)
    draw = ImageDraw.Draw(image)

    for element in config["elements"]:
        if element["type"] == "text":
# everything we use is from config, the directory which holds data from the JSON file
            what_to_draw = row[element["column"]] 
            # we use the column we find in the JSON file to return the correct data from the CSV file
            font_size = element["fontSize"]
            color_of_text = element["color"]

            font = ImageFont.truetype("Arial.ttf", font_size)
            # WILL NEED TO IMPLEMENT MORE FONTS IN THE FUTURE!
            where_to_draw = (element["x"], element["y"])
            
            draw.text(
                where_to_draw,
                what_to_draw,
                font = font,
                fill = color_of_text,
            )
    image.save(output_path)