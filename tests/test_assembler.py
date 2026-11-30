"""Тестирование ассемблера учебной виртуальной машины."""

import tempfile
import unittest
from pathlib import Path

from src.assembler import read_program
from src.assembler import translate_command
from src.assembler import translate_program
from src.assembler import encode_command
from src.assembler import encode_program
from src.assembler import write_binary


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


class TestMachineCode(unittest.TestCase):
    """Проверяет формирование машинного кода."""

    def test_encode_load_const(self):
        """Проверяет машинный код загрузки константы."""
        command = {"A": 63, "B": 850, "C": 537}

        expected = bytes.fromhex(
            "3F A9 01 40 86 00 00 00 00 00 00 00"
        )

        self.assertEqual(encode_command(command), expected)

    def test_encode_read(self):
        """Проверяет машинный код чтения из памяти."""
        command = {"A": 92, "B": 61, "C": 877}

        expected = bytes.fromhex(
            "DC 1E 00 40 DB 00 00 00 00 00 00 00"
        )

        self.assertEqual(encode_command(command), expected)

    def test_encode_write(self):
        """Проверяет машинный код записи в память."""
        command = {"A": 19, "B": 194, "C": 153, "D": 485}

        expected = bytes.fromhex(
            "13 61 00 40 26 00 A0 3C 00 00 00 00"
        )

        self.assertEqual(encode_command(command), expected)

    def test_encode_neg(self):
        """Проверяет машинный код унарного минуса."""
        command = {"A": 32, "B": 588, "C": 1022}

        expected = bytes.fromhex(
            "20 26 01 80 FF 00 00 00 00 00 00 00"
        )

        self.assertEqual(encode_command(command), expected)

    def test_command_size(self):
        """Проверяет размер одной инструкции."""
        command = {"A": 63, "B": 850, "C": 537}
        expected_size = 12

        self.assertEqual(len(encode_command(command)), expected_size)

    def test_encode_program(self):
        """Проверяет машинный код всей программы."""
        program = read_program("examples/program.json")
        result = translate_program(program)

        expected = bytes.fromhex(
            "3F A9 01 40 86 00 00 00 00 00 00 00 "
            "DC 1E 00 40 DB 00 00 00 00 00 00 00 "
            "13 61 00 40 26 00 A0 3C 00 00 00 00 "
            "20 26 01 80 FF 00 00 00 00 00 00 00"
        )

        self.assertEqual(encode_program(result), expected)

    def test_write_binary(self):
        """Проверяет запись машинного кода в файл."""
        command = {"A": 63, "B": 850, "C": 537}
        data = encode_command(command)

        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "test.bin"

            write_binary(file_path, data)

            self.assertEqual(file_path.read_bytes(), data)


if __name__ == "__main__":
    unittest.main()