import unittest
from functions.get_files_info import get_files_info


class TestGetFilesInfo(unittest.TestCase):
    def test_current_directory(self) -> None:
        result = get_files_info("calculator", ".")
        print(f"\n    Result for current directory:\n    {result}")

    def test_pkg(self) -> None:
        result = get_files_info("calculator", "pkg")
        print(f"\n    Result for 'pkg' directory:\n    {result}")

    def test_absolute_path_outside_working_dir(self) -> None:
        result = get_files_info("calculator", "/bin")
        print(f"\n    Result for '/bin' directory:\n    {result}")

    def test_parent_directory_escape(self) -> None:
        result = get_files_info("calculator", "../")
        print(f"\n    Result for '../' directory:\n    {result}")


if __name__ == "__main__":
    unittest.main()
