def count_words(file_name):
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            content = file.read()

            if not content.strip():
                print("The file is empty.")
                return

            words = content.split()
            print(f"Total number of words: {len(words)}")

    except FileNotFoundError:
        print("Error: File not found. Please check the file name.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def main():
    print("Word Count Program")
    file_name = input("Enter the file name: ")
    count_words(file_name)


if __name__ == "__main__":
    main()
