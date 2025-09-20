a = 2
b = 0.7
print(a+b,a-b,a*b,a/b)
print(type(a+b),type(a-b),type(a/b),type(a*b))
print(3.14159*(5**2))
print(round(3.14159*(5**2),2))


text = ' Hello, Python! '
a = text.strip()
a = a.replace('!',"?")
a = a.upper()
print(a)
b = a.lower()
b = b.replace('?',"!")
print(b)
assert b == "hello, python!"

from copy import deepcopy

n = [7, 2, 5]
n.append(4)
n.insert(1, 10)
n.extend([1, 1, 1])
n.remove(7)
pop1 = n.pop()
n.sort()
n.reverse()
print(n.count(2))
print(n.index(1))
cop = n.copy()
cop1 = deepcopy(n)
n.clear()
print(n, cop, cop1, pop1)



t = (1, 2, 3)
try:
    t[1] = 100
    print('net')
except:
    print('da')

t1 = (4,5)
t2 = t+t1
print(t2)
print(t2.count(3))
print(t2.index(4))
print(t)


values = [3,1,3,2,1,5,2]
unique_values = set(values) 
print(unique_values)
print(len(unique_values))
other = {2, 4, 5}
print(unique_values & other)
print((unique_values | other))
print(unique_values - other )
print(other - unique_values)



scores = {"Alice": 85, "Bob": 90}
scores["Charlie"] = 78
scores["Bob"] = 95
bob_score = scores.get("Bob")                 
dave_score = scores.get("Dave", "не найден")  
print(scores)
print("Bob:", bob_score)
print("Dave:", dave_score)
scores.pop("Alice")
print(scores)
print(len(scores))
print(scores.keys(),  scores.values())




import re
from collections import Counter


text = """
    Python is a powerful programming language. 
    It is used in data science, web development, automation, and many other fields!
    PYTHON is easy to learn, yet very versatile.
"""

def clean_text(t: str) -> str:
    """
    Переводит в нижний регистр, убирает пробелы по краям и знаки препинания,
    оставляя только буквы (латиница/кириллица) и пробелы; схлопывает множественные пробелы.
    """
    t = t.lower().strip()

    t = re.sub(r'[^a-zA-Zа-яА-ЯёЁ\s]+', ' ', t)

    t = re.sub(r'\s+', ' ', t).strip()
    return t


text_proc = text.strip().lower().replace('!', '.')

print("=== Нормализованный текст (strip + lower + replace) ===")
print(text_proc)
print()


sentences = [s.strip() for s in text_proc.split('.') if s.strip()]

print("=== Список предложений ===")
print(sentences)
print()

first_sentence = sentences[0] if sentences else ""
first_words = first_sentence.split()

count_python_in_first = first_words.count("python")
starts_with_python = first_sentence.startswith("python")
ends_with_language = first_sentence.endswith("language")

print("=== Первое предложение: операции ===")
print("Слова:", first_words)
print("Количество 'python':", count_python_in_first)
print("startswith('python'):", starts_with_python)
print("endswith('language'):", ends_with_language)
print()

total_len = len(text_proc)
count_a = text_proc.count('a')
index_data = text_proc.find('data') 

print("=== Общие метрики ===")
print("Длина текста (len):", total_len)
print("Количество букв 'a':", count_a)
print("Индекс подстроки 'data' (find):", index_data)
print()

all_words = text_proc.split()
joined_with_dash = "-".join(all_words)

print("=== Слова, соединённые через '-' ===")
print(joined_with_dash)
print()

cleaned = clean_text(text_proc)
clean_words = cleaned.split()
freq_dict = dict(Counter(clean_words))

print("=== Словарь частот слов ===")
print(freq_dict)
print()

print("Слова для частот (после clean_text):")
print(clean_words)

