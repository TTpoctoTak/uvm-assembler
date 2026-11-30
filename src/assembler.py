"""Ассемблер учебной виртуальной машины."""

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


def read_program(file_path):
    """Читает исходную программу из JSON-файла."""
    with open(file_path, "r", encoding="utf-8") as file:
        program = json.load(file)

    return program

def translate_command(command):
    """Преобразует команду в промежуточное представление."""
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