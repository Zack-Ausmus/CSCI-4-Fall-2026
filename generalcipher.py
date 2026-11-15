#Generalized with Prompts, Letters Only
englishalphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
inputletter = input("Enter a Letter to Encode: ")
position = englishalphabet.index(inputletter)

z = (position+int(input("Enter Your Number of Shifts (Right+, Left-): "))) % 26

print(englishalphabet[z])
