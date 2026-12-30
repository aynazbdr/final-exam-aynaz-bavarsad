try:

    # قسمت الف: ایجاد فایل و نوشتن یادداشت‌ها
    file = open("notes.txt", "w", encoding="utf-8")

    file.write("Learning Python\n")
    file.write("Practicing File Handling\n")
    file.write("Studying OOP\n")

    file.close()

    # قسمت ب: خواندن فایل و نمایش شماره خطوط
    file = open("notes.txt", "r", encoding="utf-8")

    line_number = 1

    while True:
        line = file.readline()

        if not line:
            break

        print(line_number, line.strip())
        line_number += 1

    file.close()

except FileNotFoundError:
    print("File not found!")

except PermissionError:
    print("Permission denied!")

except OSError:
    print("An error occurred while working with the file.")