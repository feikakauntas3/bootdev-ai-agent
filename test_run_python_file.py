
from functions.run_python_file import run_python_file


def test_main() -> None:
    result = run_python_file("calculator", "main.py")
    print ("(should print the calculator's usage instructions)")
    print(f"\n    Result for main.py:\n    {result}")

def test_main_with_args() -> None:
    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print ("(should run the calculator... which gives a kinda nasty rendered result)")
    print(f"\n    Result for main.py \"3 + 5\":\n    {result}")

def test_tests():
    result = run_python_file("calculator", "tests.py")
    print ("(should run the calculator's tests successfully)")
    print(f"\n    Result for tests.py:\n    {result}")

def test_outside_path():
    result = run_python_file("calculator", "../main.py")
    print("(this should return an error)")
    print(f"\n    Result for ../main.py:\n    {result}")

def test_fake():
    result = run_python_file("calculator", "nonexistent.py")
    print("(this should return an error)")
    print(f"\n    Result for nonexistent.py:\n    {result}")

def test_lorem():
    result = run_python_file("calculator", "lorem.txt")
    print("(this should return an error)")
    print(f"\n    Result for lorem.txt:\n    {result}")


if __name__ == "__main__":
    test_main()
    test_main_with_args()
    test_tests()
    test_outside_path()
    test_fake()
    test_lorem()
