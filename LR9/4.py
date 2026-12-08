def task4():
    text = input().split()
    words = {}
    for word in text:
        if word in words:
            words[word] += 1
        else:
            words[word] = 1

    print("Количество различных слов:",len(words))
    
    max_len = max(len(word) for word in words)
    print("Самые длинные слова:")
    for word in sorted(words):
        if len(word) == max_len:
            print(word)

    print("Самые частые слова:")
    max_count = max(words.values())
    for word in sorted(words):
        if words[word] == max_count:
            print(word)
            
    print("Самые редкие слова:")
    min_count = min(words.values())
    for word in sorted(words):
        if words[word] == min_count:
            print(word)

    print("Отсортированные слова:")
    for word in sorted(words, key=lambda x: (-words[x], x)):
        print(word, words[word])
task4()