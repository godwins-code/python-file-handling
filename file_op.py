def file_operations():
    file_1_name = input('Enter File Name: ')
    file_2_name = input('Enter Second File Name: ')

    try:
        with open(file_1_name, 'r') as file_1:
            content = file_1.read()

        modification = content.capitalize()

        with open(file_2_name, 'w') as file_2:
            file_2.write(modification)

    except FileNotFoundError:
        print('File Not Found!')
