from functions.get_file_content import get_file_content
from config import MAX_CHARS

if __name__ == "__main__":
    print('Testing lorem.txt truncation:')
    lorem = get_file_content("calculator", "lorem.txt")
    print("Length:", len(lorem))
    print("Ends with truncation message:", lorem.endswith(f'truncated at {MAX_CHARS} characters]'))

    print("\nTesting main.py:")
    print(get_file_content("calculator", "main.py")[:200], "...")

    print("\nTesting pkg/calculator.py:")
    print(get_file_content("calculator", "pkg/calculator.py")[:200], "...")

    print("\nTesting /bin/cat (should error):")
    print(get_file_content("calculator", "/bin/cat"))

    print("\nTesting nonexistent file (should error):")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))
