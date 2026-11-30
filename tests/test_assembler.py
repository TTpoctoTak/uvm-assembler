"""Тестирование ассемблера учебной виртуальной машины."""

import unittest

from src.assembler import read_program
from src.assembler import translate_command
from src.assembler import translate_program


class TestAssembler(unittest.TestCase):
    """Проверяет трансляцию команд УВМ."""

    def test_load_const(self):
        """Проверяет загрузку константы."""
        command = {
            "command": "LOAD_CONST",
            "B": 850,
            "C": 537
        }

        expected = {"A": 63, "B": 850, "C": 537}

        self.assertEqual(translate_command(command), expected)

    def test_read(self):
        """Проверяет чтение из памяти."""
        command = {
            "command": "READ",
            "B": 61,
            "C": 877
        }

        expected = {"A": 92, "B": 61, "C": 877}

        self.assertEqual(translate_command(command), expected)

    def test_write(self):
        """Проверяет запись в память."""
        command = {
            "command": "WRITE",
            "B": 194,
            "C": 153,
            "D": 485
        }

        expected = {"A": 19, "B": 194, "C": 153, "D": 485}

        self.assertEqual(translate_command(command), expected)

    def test_neg(self):
        """Проверяет команду унарного минуса."""
        command = {
            "command": "NEG",
            "B": 588,
            "C": 1022
        }

        expected = {"A": 32, "B": 588, "C": 1022}

        self.assertEqual(translate_command(command), expected)

    def test_program(self):
        """Проверяет трансляцию полной программы."""
        program = read_program("examples/program.json")

        expected = [
            {"A": 63, "B": 850, "C": 537},
            {"A": 92, "B": 61, "C": 877},
            {"A": 19, "B": 194, "C": 153, "D": 485},
            {"A": 32, "B": 588, "C": 1022}
        ]

        self.assertEqual(translate_program(program), expected)

    def test_unknown_command(self):
        """Проверяет неизвестную команду."""
        command = {"command": "UNKNOWN"}

        with self.assertRaises(ValueError):
            translate_command(command)

    def test_missing_field(self):
        """Проверяет отсутствие обязательного поля."""
        command = {"command": "LOAD_CONST", "B": 850}

        with self.assertRaises(ValueError):
            translate_command(command)

    def test_invalid_type(self):
        """Проверяет неправильный тип значения."""
        command = {
            "command": "LOAD_CONST",
            "B": 850,
            "C": "537"
        }

        with self.assertRaises(ValueError):
            translate_command(command)

    def test_invalid_range(self):
        """Проверяет выход значения за допустимый диапазон."""
        command = {
            "command": "LOAD_CONST",
            "B": 850,
            "C": 16777216
        }

        with self.assertRaises(ValueError):
            translate_command(command)


if __name__ == "__main__":
    unittest.main()