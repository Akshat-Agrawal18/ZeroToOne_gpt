with open ('ZeroToOne.txt', 'r', encoding='utf-8') as f:
    text1=f.read()

with open ('Standford.txt', 'r', encoding='utf-8') as f:
    text2=f.read()

with open ('PeterThiel.txt', 'r', encoding='utf-8') as f:
    text3=f.read()

text = text3+text2+text1
#print(f"Length of Dataset characters: {len(text)}")

#print(text[:1000])

chars = sorted(list(set(text)))
vocab_len = len(chars)
print(chars)
# def main();
#     len_text()

# main()