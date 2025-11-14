def count_words(text):
    words_counts={}
    words=text.lower().split()
    for word in words:
        if word.endswith('.') or word.endswith(',') or word.endswith('!') or word.endswith('?'):
            word= word[ :-1]
        words_counts[word] = words_counts.get(word, 0) + 1
    return words_counts
text="AI is the future. The future is now."
result=count_words(text)
print(result)
