file = input("File: ").lower()
if file.endswith((".gif", ".jpg", ".jpeg", ".png", ".pdf", ".txt", ".zip")):
    print(file[file.rfind(".") + 1 :].upper())
else:
    print("application/octet-stream")
