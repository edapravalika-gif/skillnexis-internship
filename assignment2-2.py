with open("sample.txt", "r") as file:
        data = file.read()
        word_count = len(data.split())
        print("Word count:", word_count)
        line_count = len(data.splitlines())
        print("Lines count:",line_count)
        char_count=len(data)
        print("Character count:",char_count)
