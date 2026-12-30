try:
    with open("shopping.txt", "w", encoding="utf-8") as file:
        file.writelines(["شیر\n", "نان\n", "تخم مرغ\n", "پنیر\n", "برنج\n"])

    with open("shopping.txt", "r", encoding="utf-8") as file:
        content = file.read()

    print(content)

    if "شیر" in content:
        print("کلمه «شیر» در فایل وجود دارد.")
    else:
        print("کلمه «شیر» در فایل وجود ندارد.")

except OSError as e:
    print("خطا در کار با فایل:", e)
