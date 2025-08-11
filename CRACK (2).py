from string import ascii_letters, punctuation

for i in ascii_letters + punctuation:
    for j in ascii_letters+punctuation:
        for k in ascii_letters+punctuation:
            for l in ascii_letters+punctuation:
                print(i,j,k,l)

  