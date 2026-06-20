
from src.domain.base_conversion.converter import convert_base


def test_binary_to_hex():
    assert convert_base('101101', 2, 16) == '2D'
