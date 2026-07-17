import random 
import prizes
import names

n = names.get_names()

p = prizes.get_prizes()

final_list = list(zip(random.sample(n,3), p))

print(final_list)

for i in range(2,-1, -1):
    fl  = final_list[i]
    name = fl[0]
    prize = fl[1]
    if i == 0:
        print("GRAND PRIZE to ", name,  prize)
    else:
        print(name, prize)
