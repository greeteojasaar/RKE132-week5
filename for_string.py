#Käib läbi iga tähe sõnes ja prindib selle välja

text="Phyton"

# for letter in text:
#     print(letter)

lenght=len(text)
print(lenght)

#prindi sõne tagurpidi
for letter in range(len(text)-1,-1,-1):
    print(text[letter])