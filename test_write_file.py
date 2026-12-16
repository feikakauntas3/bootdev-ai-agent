
from functions.write_file import write_file


def test_latin_shit():
    result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(f"\n    Result for \"lorem.txt\", \"wait, this isn't lorem ipsum\": {result}")

def test_more_lorem() -> None:
    result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(f"\n    Result for \"pkg/morelorem.txt\", \"lorem ipsum dolor sit amet\":\n    {result}")



def test_absolute_path_outside_working_dir() -> None:
    result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(f"\n    Result for \"/tmp/temp.txt\", \"this should not be allowed\":\n    {result}")




if __name__ == "__main__":
    test_latin_shit()
    test_more_lorem()
    test_absolute_path_outside_working_dir()
