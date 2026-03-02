from functions.get_files_info import get_files_info

if __name__ == "__main__":
    print('get_files_info("calculator", "."):')
    print("Result for current directory:")
    print("  " + get_files_info("calculator", ".").replace("\n", "\n  "))

    print("\nget_files_info(\"calculator\", \"pkg\"):")
    print("Result for 'pkg' directory:")
    print("  " + get_files_info("calculator", "pkg").replace("\n", "\n  "))

    print("\nget_files_info(\"calculator\", \"/bin\"):")
    print("Result for '/bin' directory:")
    print("    " + get_files_info("calculator", "/bin"))

    print("\nget_files_info(\"calculator\", \"../\"):")
    print("Result for '../' directory:")
    print("    " + get_files_info("calculator", "../"))
