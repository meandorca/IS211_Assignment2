import argparse
import urllib.request
import logging
import sys
import csv
from datetime import datetime

def downloadData(url):
    with urllib.request.urlopen(url) as response:
        return response.read().decode('utf-8')

def processData(csvData):
    personData = {}
    logger = logging.getLogger('assignment2')

    lines = csvData.splitlines()
    reader = csv.reader(lines)
    next(reader)

    for line_num, row in enumerate(reader, start=2):
        try:
            person_id = int(row[0])
            name = row[1]
            birthday_str = row[2]
            birthday_str = birthday_str.replace('*', '/').replace('-', '/')
            birthday = datetime.strptime(birthday_str, "%d/%m/%Y").date()
            personData[person_id] = (name, birthday)
        except Exception:
            logger.error(f"Error processing line #{line_num} for ID #{row[0]}")

    return personData

def displayPerson(id, personData):
    if id in personData:
        name, birthday = personData[id]
        print(f"Person #{id} is {name} with a birthday of {birthday}")
    else:
        print("No user found with that id")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--url', required=True, help='URL of the CSV file')
    args = parser.parse_args()

    logging.basicConfig(
        filename='errors.log',
        level=logging.ERROR,
        format='%(levelname)s:%(name)s:%(message)s'
    )

    try:
        csvData = downloadData(args.url)
    except Exception as e:
        print(f"Error downloading data: {e}")
        sys.exit(1)

    personData = processData(csvData)

    while True:
        try:
            user_input = int(input("Enter an ID to lookup (<=0 to exit): "))
            if user_input <= 0:
                sys.exit(0)
            displayPerson(user_input, personData)
        except ValueError:
            print("Please enter a valid integer.")

if __name__ == "__main__":
    main()
