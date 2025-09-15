import datetime
import logging
import urllib.request
import random
import argparse
import pprint

def downloadData(url):
    input_url = urllib.request.urlopen(url)
    data = input_url.read()
    text = data.decode('utf-8')
    return text

def processData(file):
    personData = {}
    logger =logging.getLogger('assignment2')
    lines = file.strip().split('\n')
    for i, line in enumerate(lines, 1):
        try:
            parts = line.strip().split(',')
            person_id = int(parts[0])
            name = parts[1]
            birthdate = datetime.datetime.strptime(parts[2], '%d/%m/%Y').date()
            personData[person_id] = (name, birthdate)
        except (ValueError, IndexError):
            line_number = i + 1
            try:
                id_log = parts[0]
            except IndexError:
                id_log = 'N/A'
            logger.error(f"Error processing line #{line_number} for ID #{id_log}")
    return personData

def displayPerson(id, personData):
    if id in personData:
        name, birthdate = personData[id]
        birthday_str = birthdate.strftime('%Y-%m-%d')
        print(f"Person #{id} is {name} with a birthday of {birthday_str}")
    else:
        print(f"No user found with that id")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", help="The URL of the CSV file to download.", required=True)
    args = parser.parse_args()
    logging.basicConfig(
        filename='errors.log',
        level = logging.ERROR,
        format = '%(message)s',
        filemode = 'w'
    )
    try:
        csvData = downloadData(args.url)
    except Exception as e:
        print(f"An error occurred while trying to download the data: {e}")
        return
    personData = processData(csvData)
    while True:
        try:
            userinput = input("Please enter an ID number to lookup or enter 0 to exit: ")
            user_id = int(userinput)
            if user_id <= 0:
                break
            else:
                displayPerson(user_id, personData)
        except ValueError:
            print("Invalid input. Please enter a number.")

if __name__ == '__main__':
    main()