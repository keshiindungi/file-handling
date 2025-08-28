def read_user_file():
    filename = input("📁 Enter the filename to read: ")

    try:
        with open(filename, "r") as f:
            print("📄 File content:\n")
            print(f.read())

    except FileNotFoundError:
        print("❌ File not found.")
    except PermissionError:
        print("❌ Permission denied.")
    except Exception as e:
        print(f"⚠ Unexpected error: {e}")

read_user_file()
