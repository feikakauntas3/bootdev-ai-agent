
from functions.get_file_content import get_file_content



def test_latin_shit():
    result = get_file_content("calculator", "lorem.txt")
    print(f"lorem.txt length: {len(result)}")
    print(f"lorem.txt truncated: {'truncated' in result}")

def test_main() -> None:
    result = get_file_content("calculator", "main.py")
    print(f"\n    Result for main.py:\n    {result}")

def test_pkg() -> None:
    result = get_file_content("calculator", "pkg/calculator.py")
    print(f"\n    Result for 'pkg/calculator.py':\n    {result}")

def test_absolute_path_outside_working_dir() -> None:
    result = get_file_content("calculator", "/bin/cat")
    print(f"\n    Result for '/bin/cat' directory:\n    {result}")

def test_fake() -> None:
    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print(f"\n    Result for 'pkg/does_not_exist.py' directory:\n    {result}")


if __name__ == "__main__":
    test_latin_shit()
    test_main()
    test_pkg()
    test_absolute_path_outside_working_dir()
    test_fake()
