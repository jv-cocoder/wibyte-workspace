#print("Heya! What's your name: ", end='')
#name = input()
name='Bubs'
print()
print('H   H', 'IIIII', sep='   ')
print('H   H', '  I  ', sep='   ')
print('HHHHH', '  I  ', sep='   ')
print('H   H', '  I  ', sep='   ')
print('H   H', 'IIIII', sep='   ', end='   ')
print(name, '!', sep='')

print("\n\n")

caligraphy = dict()
# Can be extended to all letters
'''
a
through
z
'''
caligraphy['H'] = ['H   H', 'H   H', 'HHHHH', 'H   H', 'H   H']
caligraphy['I'] = ['IIIII', '  I  ', '  I  ', '  I  ', 'IIIII']

s='HI'
for j in range(5):
  for i in range(len(s)):
    print(caligraphy[s[i]][j], '   ', end='')
  print()
