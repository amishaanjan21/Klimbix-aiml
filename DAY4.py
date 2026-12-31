marks = [78, 92, 65, 88, 81]
print("Average:", sum(marks) / len(marks))   
print("Highest:", max(marks))              
print("Lowest:", min(marks))  

friends = {
    "Riya": "Python",
    "Aman": "C++",
    "Sneha": "Java",
    "Rahul": "JavaScript"}
for name, language in friends.items():
    print(f"{name} loves {language}")

sentence = input("Enter a sentence: ").lower()
counts = {}
for word in sentence.split():
    counts[word] = counts.get(word, 0) + 1
for word, count in counts.items():
    print(word, ":", count)

evens = [n for n in range(1, 51) if n % 2 == 0]
print(evens)
