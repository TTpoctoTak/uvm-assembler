"""Ассемблер учебной виртуальной машины."""

import argparse
import json


OPCODES = {
    "LOAD_CONST": 63,
    "READ": 92,
    "WRITE": 19,
    "NEG": 32
}

COMMAND_FIELDS = {
    "LOAD_CONST": ("B", "C"),
    "READ": ("B", "C"),
    "WRITE": ("B", "C", "D"),
    "NEG": ("B", "C")
}

FIELD_BITS = {
    "LOAD_CONST": {"B": 23, "C": 24},
    "READ": {"B": 23, "C": 23},
    "WRITE": {"B": 23, "C": 23, "D": 15},
    "NEG": {"B": 23, "C": 23}
}

FIELD_SHIFTS = {
    "A": 0,
    "B": 7,
    "C": 30,
    "D": 53
}

MIN_FIELD_VALUE = 0
COMMAND_SIZE = 12


def read_program(file_path):
    """Читает исходную программу из JSON-файла."""
    with open(file_path, "r", encoding="utf-8") as file:
        program = json.load(file)

    return program


def validate_command(command):
    """Проверяет название команды и значения её полей."""
    name = command.get("command")

    if name not in OPCODES:
        raise ValueError(f"Неизвестная команда: {name}")

    for field in COMMAND_FIELDS[name]:
        if field not in command:
            raise ValueError(f"Отсутствует поле {field}")

        value = command[field]
        bits = FIELD_BITS[name][field]
        max_value = (2 ** bits) - 1

        if type(value) is not int:
            raise ValueError(f"Поле {field} должно быть целым числом")

        if not MIN_FIELD_VALUE <= value <= max_value:
            raise ValueError(f"Недопустимое значение поля {field}")


def translate_command(command):
    """Преобразует команду в промежуточное представление."""
    validate_command(command)

    name = command["command"]
    result = {"A": OPCODES[name]}

    for field in COMMAND_FIELDS[name]:
        result[field] = command[field]

    return result


def translate_program(program):
    """Преобразует все команды исходной программы."""
    result = []

    for command in program:
        result.append(translate_command(command))

    return result


def encode_command(command):
    """Преобразует одну команду в машинный код."""
    result = 0

    for field, value in command.items():
        result = result | (value << FIELD_SHIFTS[field])

    return result.to_bytes(COMMAND_SIZE, byteorder="little")


def encode_program(program):
    """Формирует машинный код всей программы."""
    result = bytearray()

    for command in program:
        result.extend(encode_command(command))

    return bytes(result)


def write_binary(file_path, data):
    """Записывает машинный код в бинарный файл."""
    with open(file_path, "wb") as file:
        file.write(data)


def parse_arguments():
    """Обрабатывает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Ассемблер учебной виртуальной машины"
    )

    parser.add_argument(
        "input",
        help="Путь к исходному JSON-файлу"
    )

    parser.add_argument(
        "output",
        help="Путь к выходному бинарному файлу"
    )

    parser.add_argument(
        "--test",
        action="store_true",
        help="Включить режим тестирования"
    )

    return parser.parse_args()


def print_program(program):
    """Выводит промежуточное представление программы."""
    for command in program:
        fields = []

        for field, value in command.items():
            fields.append(f"{field}={value}")

        print(", ".join(fields))


def print_binary(data):
    """Выводит машинный код в шестнадцатеричном формате."""
    for position in range(0, len(data), COMMAND_SIZE):
        command = data[position:position + COMMAND_SIZE]
        values = []

        for value in command:
            values.append(f"0x{value:02X}")

        print(", ".join(values))


def main():
    """Запускает ассемблер."""
    args = parse_arguments()

    try:
        program = read_program(args.input)
        result = translate_program(program)
        binary = encode_program(result)

        write_binary(args.output, binary)

        print(f"Ассемблировано команд: {len(result)}")

        if args.test:
            print_binary(binary)

    except (OSError, ValueError) as error:
        print(f"Ошибка: {error}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())