def words(text):
    clean = "".join(char.lower() if char.isalnum() else " " for char in text)
    return clean.split()
