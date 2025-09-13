def read_file():
    with open('welcome.txt') as text_file:
        text_data = text_file.read()
        print(text_data)


def read_file_line_by_line():
    with open('welcome.txt') as lines_doc:
        for line in lines_doc.readlines():
            print(line)


def read_line():
    with open('welcome.txt') as line_doc:
        first_line = line_doc.readline()
        print(first_line)
        second_line = line_doc.readline()
        print(second_line)


def create_and_over_write_file():
    with open('bad_bands.txt', 'w') as bad_bands_doc:
        bad_bands_doc.write('The Beatles\n')


def create_and_append_write_file():
    with open('bad_bands.txt', 'a') as cool_dogs_file:
        cool_dogs_file.write('Air Buddy\n')


def without_with():
    file = open('welcome.txt', 'a')
    file.write('\nJust checking')
    # But we need to remember to close the file
    file.close()


def with_with():
    with open('welcome.txt', 'a') as file:
        file.write('\nJust checking')


def read_csv():
    with open('logger.csv') as log_csv_file:
        print(log_csv_file.read())


def read_csv_by_dictionary():
    import csv

    with open('logger.csv') as file:
        csv_dict = csv.DictReader(file)
        print(csv_dict)
        print(type(csv_dict))
        for row in csv_dict:
            print(row)
            print(row['Name'])


def read_csv_by_dictionary_with_delimiter():
    import csv

    with open('logger.csv') as file:
        books_reader = csv.DictReader(file, delimiter='@')
        print(books_reader)
        # [print(book) for book in books_reader]  # this will make 65 not work,
        # as we're working with file, we can't use comprehension multiple times
        isbn_list = [book for book in books_reader]
        print(isbn_list)


def write_csv_file():
    fields = ['time', 'address', 'limit']
    access_log = [
        {'time': '08:39:37', 'limit': 844404, 'address': '1.227.124.181'},
        {'time': '13:13:35', 'limit': 543871, 'address': '198.51.139.193'},
        {'time': '19:40:45', 'limit': 3021, 'address': '172.1.254.208'},
        {'time': '18:57:16', 'limit': 67031769, 'address': '172.58.247.219'},
        {'time': '21:17:13', 'limit': 9083, 'address': '124.144.20.113'},
        {'time': '23:34:17', 'limit': 65913, 'address': '203.236.149.220'},
        {'time': '13:58:05', 'limit': 1541474, 'address': '192.52.206.76'},
        {'time': '10:52:00', 'limit': 11465607, 'address': '104.47.149.93'},
        {'time': '14:56:12', 'limit': 109, 'address': '192.31.185.7'},
        {'time': '18:56:35', 'limit': 6207, 'address': '2.228.164.197'}]

    import csv

    with open('logger2.csv', 'w') as logger_csv:
        log_writer = csv.DictWriter(logger_csv, fieldnames=fields)
        print(log_writer)
        log_writer.writeheader()
        for line in access_log:
            print(line)
            log_writer.writerow(line)


def read_json_file():
    import json

    with open('message.json') as message_json:
        message = json.load(message_json)
        print(message)


def write_json_file():
    data_payload = [{
        'name': 'Sam',
        'role': 'CEO of IBA academy'
    }]

    import json

    with open('data.json', 'w') as data_json:
        print(data_json)
        json.dump(data_payload, data_json)


print(open('welcome.txt'))
print(open('welcome.txt', 'r'))
print(open('welcome.txt', 'w'))
print(open('welcome.txt', 'a'))

# read_file()
# read_file_line_by_line()
# read_line()
# create_and_over_write_file()
# create_and_append_write_file()
# with_with()
# without_with()
# read_csv()
read_csv_by_dictionary()
# read_csv_by_dictionary_with_delimiter()
# write_csv_file()
# read_json_file()
# write_json_file()
