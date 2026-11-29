import sys
import torch

reconfigure = getattr(sys.stdout, "reconfigure", None)

if callable(reconfigure):
    reconfigure(encoding="utf-8", errors="replace")

with open('text.txt', 'r', encoding='utf-8') as f:
    text = f.read()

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

data = torch.tensor(encode(text), dtype=torch.long)

def tensor():
    print(data.shape, data.dtype)
    print(data[:10])

#training data and validation data

n = int(0.9*len(data))
train = data[:n]
valid = data[n:]

block_size = 8
train[:block_size+1]

x = train[:block_size]
y = train[1:block_size+1]

for t in range(block_size):
    context = x[:t+1]
    target = y[t]
    #print(f"input: {context} and target: {target}")

torch.manual_seed(1337)

batch_size = 4
block_size = 8

def get_batch(split):
    data = train if split == 'train' else valid
    ix = torch.randint(len(data)-block_size,(batch_size,))
    x = torch.stack([data[i:i+block_size] for i in ix])
    y = torch.stack([data[i+1:i+block_size+1] for i in ix])
    return x, y

def main():
    pass
main()