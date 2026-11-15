encodea='A'
encodeb='B'
encodec='C'
y1= ord(encodea)
y2= ord(encodeb)
y3= ord(encodec)
z1= y1 + 1
z2= y2 + 1
z3= y3 + 1

print(chr(z1))
print(chr(z2))
print(chr(z3))

decodez1=z1-1
decodez2=z2-1
decodez3=z3-1

print(chr(decodez1))
print(chr(decodez2))
print(chr(decodez3));

