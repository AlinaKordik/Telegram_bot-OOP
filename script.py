documents = [
    {"type": "passport", "number": "2207 876234", "name": "Василий Гупкин"},
    {"type": "invoice", "number": "11-2", "name": "Геннадий Покемонов"},
    {"type": "insurance", "number": "10006", "name": "Аристарх Павлов"},
    {"type": "driver license", "number": "5455 028765", "name": "Василий Иванов"},
]

directories = {
    '1': ['2207 876234', '11-2', '5455 028765'],
    '2': ['10006'],
    '3': []
}


def get_name(doc_number):
    for key in documents:
        if key["number"] == doc_number:
            return (key["name"])
        else:
            return 'Документ не найден'


def get_directory(doc_number):
    for shelf_number, doc_numbers in directories.items():

        if doc_number in doc_numbers:
            return shelf_number
    return 'Полки с таким документом не найдено'


def add(document_type, number, name, shelf_number):
    d = {"type": document_type, "number": number, "name": name}
    documents.append(d)
    shelf_number = str(shelf_number)
    if shelf_number in directories.keys():
        return directories[shelf_number].append(number)

    return add()


if __name__ == '__main__':
    print(get_name("10006"))
    print(get_directory("11-2"))
    print(get_name("101"))
    add('international passport', '311 020203', 'Александр Пушкин', 3)
    print(get_directory("311 020203"))
    print(get_name("311 020203"))
    print(get_directory("311 020204"))