[README.md](https://github.com/user-attachments/files/36410671/README.md)
# Diploma Generator

A small Python tool that generates personalized diplomas from a list of students. It reads names and grades from a CSV file, ranks the students by grade, picks the matching diploma design (1st, 2nd, 3rd place or participation), and writes each student's name and grade onto it.

## How it works

1. Student data is loaded from `students.csv`.
2. The distinct grades are sorted in descending order to determine the ranking. Students with the same grade share the same place (e.g. two students with 8.7 both get 2nd place).
3. For each student, the diploma background is chosen by rank:

   | Rank | Template |
   |------|----------|
   | 1st  | `First Place.png` |
   | 2nd  | `Second Place.png` |
   | 3rd  | `Third Place.png` |
   | 4th and below | `Participation.png` |

4. Text fields (name, grade) are drawn onto the template at the positions defined in `template.json`.
5. The finished diploma is saved to `generated/`.

## Project structure

```
.
├── generator.py        # Main script
├── template.json       # Which columns to print, and where
├── students.csv        # Input data
├── templates/          # Diploma background images
│   ├── First Place.png
│   ├── Second Place.png
│   ├── Third Place.png
│   └── Participation.png
├── generated/          # Output (git-ignored)
└── .gitignore
```

## Requirements

- Python 3.8+
- [Pillow](https://pypi.org/project/pillow/)

```bash
pip install pillow
```

## Usage

1. Put your students in `students.csv` (see format below).
2. Make sure the four diploma images are in the `templates/` folder.
3. Run:

   ```bash
   python generator.py
   ```

## Input format

`students.csv` must have a header row with these columns:

```csv
NUME,NOTA
Ion Popescu,9.5
Maria Ionescu,8.7
Virgil Cornea,8.7
Andrei Vasilescu,6.2
```

| Column | Description |
|--------|-------------|
| `NUME` | Full name of the student ("Nume și prenume") |
| `NOTA` | Grade from 1 to 10, using `.` as the decimal separator |

## Configuring text placement

`template.json` controls what gets printed on each diploma and where. Each entry in `elements` describes one text field:

```json
{
    "elements": [
        { "type": "text", "column": "NUME", "x": 600, "y": 390, "fontSize": 60 },
        { "type": "text", "column": "NOTA", "x": 700, "y": 750, "fontSize": 50 }
    ]
}
```

| Key | Meaning |
|-----|---------|
| `type` | Element type. Currently only `text` is supported |
| `column` | The CSV column whose value is printed |
| `x`, `y` | Position in pixels, measured from the top-left corner of the image |
| `fontSize` | Font size in points |

To print another CSV column, add a new entry with its column name. If you change the template images, adjust `x` and `y` to match.

## Known limitations / TODO

- Font path is Windows-only. The script uses `C:/Windows/Fonts/arial.ttf`. On macOS/Linux, change it to a font available on your system. Make sure the font supports Romanian diacritics (ă, â, î, ș, ț).
- Output is not saved yet.** The script currently previews each diploma with `img.show()`. The line that saves to `generated/<NUME>.png` is commented out, so enable it (and create the `generated/` folder) once the layout looks right.
- **Template filenames. The script expects `templates/First Place.png` etc. (with spaces), so rename the image files or update the paths accordingly.
- **Text is not centered. Text is drawn starting at the given `x`, so long names may not align with the signature line. Centering is a possible improvement.
-Fields not yet filled in. The templates also include *Denumirea concursului*, *Data*, *Semnătura* and a logo placeholder. These are currently left blank.

