import os
class Sentence:
    def __init__(self, content=""):
        if isinstance(content, str):
            self.words = content.split()
        elif isinstance(content, list):
            self.words = list(content)
        else:
            self.words = []
    def __len__(self):
        return len(self.words)
    def __getitem__(self, index):
        return self.words[index]
    def __setitem__(self, index, value):
        self.words[index] = value
    def __add__(self, other):
        if isinstance(other, Sentence):
            return Sentence(self.words + other.words)
        elif isinstance(other, str):
            return Sentence(self.words + [other])
        raise TypeError("Непідтримуваний тип операнда для +")
    def __sub__(self, other):
        if isinstance(other, Sentence):
            words_to_remove = set(other.words)
            return Sentence([w for w in self.words if w not in words_to_remove])
        elif isinstance(other, str):
            return Sentence([w for w in self.words if w != other])
        raise TypeError("Непідтримуваний тип операнда для -")
    def __contains__(self, item):
        return item in self.words
    def __str__(self):
        return " ".join(self.words)
def process_text(filename, replacements, words_to_delete):
    if not os.path.exists(filename):
        print(f"Файл {filename} не знайдено.")
        return 0
    with open(filename, 'r', encoding='utf-8') as file:
        text = file.read()
    sentence = Sentence(text)
    for i in range(len(sentence)):
        clean_word = sentence[i].strip(".,!?;:\"'()")
        if clean_word in replacements:
            sentence[i] = sentence[i].replace(clean_word, replacements[clean_word])
    for word in words_to_delete:
        sentence = sentence - word
    print("--- Відкоригований текст ---")
    print(sentence)
    return len(sentence)
if __name__ == "__main__":
    test_filename = "test_text.txt"
    with open(test_filename, "w", encoding="utf-8") as f:
        f.write("Це дуже старий текст. Він містить погані слова та зайвий сміття.")
    replace_dict = {"старий": "новий", "погані": "гарні"}
    delete_list = ["зайвий", "сміття.", "дуже", "та"]
    final_word_count = process_text(test_filename, replace_dict, delete_list)
    print(f"\nЗагальна кількість слів: {final_word_count}")
    if os.path.exists(test_filename):
        os.remove(test_filename)