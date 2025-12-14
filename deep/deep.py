question = input('What is the Answer to the Great Question of Life, the Universe, and Everything? ')
question = question.lower().strip()
answer = ['42', 'forty-two', 'forty two']
if question in answer:
    print('Yes')
else:
    print('No')
