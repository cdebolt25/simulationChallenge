import random

flip = random.random()
print('🪙 Flipping the coin...')
if flip < 0.5:
    print('Chance gets punched')
    result = 'heads'
else:
    print('Tommy gets punched')
    result = 'tails'
print(f'Coin landed on: {result}')