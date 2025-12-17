import csv


def load_csv_data(file_path):
    """
    Загружает данные из CSV-файла в список словарей.
    """
    data = []
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            csv_reader = csv.DictReader(file)
            for row in csv_reader:
                data.append(row)
    except FileNotFoundError:
        print(f"Ошибка: Файл {file_path} не найден.")
        return []
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return []
    
    return data


def parse_user_data(user_data):
    """
    Извлекает и преобразует данные пользователя.
    """
    name = user_data.get('name', '').strip()
    sex = user_data.get('sex', '').strip()
    age = user_data.get('age', '').strip()
    
    try:
        age_int = int(float(age))
    except (ValueError, TypeError):
        age_int = age
    
    device_type = user_data.get('device_type', '').strip()
    device_type_ru = {
        'mobile': 'мобильного',
        'tablet': 'планшета',
        'desktop': 'компьютера',
        'laptop': 'ноутбука'
    }.get(device_type, device_type)
    
    browser = user_data.get('browser', '').strip()
    bill = user_data.get('bill', '').strip()
    region = user_data.get('region', '').strip()
    
    return {
        'name': name,
        'sex': sex,
        'age': age_int if isinstance(age_int, int) else age,
        'device_type': device_type_ru,
        'browser': browser,
        'bill': bill,
        'region': region
    }


def create_user_description(parsed_data):
    """
    Формирует текстовое описание пользователя.
    """
    name = parsed_data['name']
    sex = parsed_data['sex']
    age = parsed_data['age']
    device_type = parsed_data['device_type']
    browser = parsed_data['browser']
    bill = parsed_data['bill']
    region = parsed_data['region']
    
    verb_ending = "ла" if sex == 'female' else "л"
    
    description = f"Пользователь {name} "
    description += f"{'женского' if sex == 'female' else 'мужского'} пола, "
    description += f"{age} лет "
    description += f"соверши{verb_ending} покупку на {bill} у.е. "
    description += f"с {device_type} браузера {browser}."
    
    if region and region != '-':
        description += f" Регион, из которого совершалась покупка: {region}."
    
    return description


def generate_descriptions(users_data):
    """
    Генерирует описания для всех пользователей.
    """
    descriptions = []
    
    for user in users_data:
        parsed_data = parse_user_data(user)
        description = create_user_description(parsed_data)
        descriptions.append(description)
    
    return descriptions


def save_descriptions_to_file(descriptions, output_file):
    """
    Сохраняет описания в текстовый файл.
    """
    try:
        with open(output_file, 'w', encoding='utf-8') as file:
            for i, description in enumerate(descriptions, 1):
                file.write(f"{description}\n")
                if i < len(descriptions):
                    file.write("\n")
        
        print(f"Описания успешно сохранены в файл: {output_file}")
        print(f"Всего обработано записей: {len(descriptions)}")
        
    except Exception as e:
        print(f"Ошибка при сохранении файла: {e}")


def main():
    """
    Основная функция программы, координирующая все шаги обработки.
    """
    input_file = 'web_clients_correct.csv'
    output_file = 'user_descriptions.txt'
    
    print("Загрузка данных...")
    users_data = load_csv_data(input_file)
    
    if not users_data:
        print("Не удалось загрузить данные. Завершение работы.")
        return
    
    print(f"Загружено {len(users_data)} записей")
    
    if len(users_data) == 0:
        print("Файл не содержит данных. Завершение работы.")
        return
    
    print("\nПример первой записи:")
    print(f"Имя: {users_data[0]['name']}")
    print(f"Пол: {users_data[0]['sex']}")
    print(f"Возраст: {users_data[0]['age']}")
    print(f"Устройство: {users_data[0]['device_type']}")
    print(f"Браузер: {users_data[0]['browser']}")
    print(f"Сумма: {users_data[0]['bill']}")
    print(f"Регион: {users_data[0]['region']}")
    
    print("\nГенерация описаний...")
    descriptions = generate_descriptions(users_data)
    
    print("\nПример первого описания:")
    print(descriptions[0] if descriptions else "Нет описаний")
    
    print("\nСохранение в файл...")
    save_descriptions_to_file(descriptions, output_file)


main()