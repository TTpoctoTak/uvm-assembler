"""Ассемблер учебной виртуальной машины."""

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