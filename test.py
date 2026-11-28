import sys
import torch

reconfigure = getattr(sys.stdout, "reconfigure", None)

if callable(reconfigure):
    reconfigure(encoding="utf-8", errors="replace")

with open('text.txt', 'r', encoding='utf-8') as f:
    text = f.read()

def main():
    enc_dec()

def len_dataset():
    print(f"Length of Dataset characters: {len(text)}")

def thousand_char():
    print(text[:1000])

chars = sorted(list(set(text)))
vocab_len = len(chars)

def get_chars():
    print(''.join(chars))
    print(vocab_len)


'''mapping_chars'''
chri = {chr:i for i,chr in enumerate(chars)}
ichr = {i:chr for i,chr in enumerate(chars)}
encode = lambda c: [chri[i] for i in c]
decode = lambda d: ''.join([ichr[j] for j in d])

def enc_dec():
    print(encode("Hello World!"))
    print(decode(encode("Hello World!")))

main()