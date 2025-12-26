import subprocess

def test_main_output():
    result = subprocess.run(['python', 'main.py'], capture_output=True, text=True)
    assert result.stdout.strip() == 'Hello, World!'