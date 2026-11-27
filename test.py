with open('text.txt', 'r', encoding='utf-8') as f:
    text = f.read()

def main():
    thousand_char()

def len_dataset():
    print(f"Length of Dataset characters: {len(text)}")

def thousand_char():
    print(text[:1000])

def chars():
    chars = sorted(list(set(text)))
    vocab_len = len(chars)
    print(chars)
    return chars

# def mapping_chars():
#     chri = {chr:i for i,chr in enumerate(chars())}
#     ichr = {i:chr for chr,i in enumerate(chars())}
#     encode = lambda c: [chri[i] for i in c]
#     decode = lambda c: ''.join([ichr[i] for i in c])

main()