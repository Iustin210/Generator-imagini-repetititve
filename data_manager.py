# this code takes the data from the CSV file, which is based on the chosen template of the user

import csv

def load_data(csv_path):
    with open(csv_path, "r", encoding = "utf-8-sig", newline= "") as file: 
# on windows, the default newline character is '\r\n', while on Unix-based systems (like Linux and macOS), it's '\n'
# The newline="" argument ensures that the CSV reader handles newlines consistently across platforms.
        reader = csv.DictReader(file)
        data = list(reader)

    if reader.fieldnames is None:
        raise ValueError("CSV-ul nu contine coloane.")
    if not data:
        raise ValueError("CSV-ul nu contine date.")

    return reader.fieldnames, data
# returns the colmun headers and an object list with the data from the CSV

def validate_data(columns, config):
    for element in config["elements"]:
        if element["type"] == "text":
            column = element["column"]
            if column not in columns:
                raise ValueError(f"Coloana {column} nu exista in CSV.")
# this function simply validates if a Column header exists in the CSV