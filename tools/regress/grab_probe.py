"""Read the live hover slot, independently of diagnostic heap candidates."""
import re


def builtin_hover_id(text):
    values = re.findall(
        r'^  命中 0x[0-9A-Fa-f]+ · 指针槽 0x[0-9A-Fa-f]+ · 对象 0x[0-9A-Fa-f]+ · id=(\d+)$',
        text, re.MULTILINE)
    return int(values[0]) if len(values) == 1 else None
