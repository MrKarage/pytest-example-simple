import pytest
from unittest.mock import patch
import builtins

@patch('builtins.input', side_effect=['Alice', '25'])
def test_main(mock_input, capsys):
    import main
    captured = capsys.readouterr()
    assert captured.out == 'Hello, Alice! You are 25 years old.\n'