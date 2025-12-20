import time 

BLUE = '\u001b[44m'
WHITE = '\u001b[47m'
END = '\u001b[0m'
RED = '\u001b[41m'
BLACK = '\u001b[40m'


h = 20
w = 40

print('#1')
for y in range(h):
    if y == h//2 or y == h//2+1 or y == h//2-1:
        print(f"{BLUE}  {END}" * w)  
        time.sleep(0.1)

    else:
        for x in range(w):
            # if x in []
            if x == w//3 or x == w//3 - 1 or x == w//3 - 2:
                print(f"{BLUE}  {END}", end="")
            else:
                print(f"{WHITE}  {END}", end="")
        print()
        time.sleep(0.1)

print("#2")

h, w = 20, 40
R = 6

for y in range(-10,11):
    for x in range(-20,21):
        diam_1 = (x-R)**2 + (y)**2
        diam_2 = (x+R)**2 + (y)**2
        if diam_1 <= (R**2) or diam_2 <= R**2:
            print(f"{BLACK}  {END}", end="")
        else:
            print(f"{WHITE}  {END}", end="")
    print()
    time.sleep(0.1)


h, w = 15, 40
print('#3')
for y in range(h, -1, -1):
        for x in range(w + 1):
            if x/2== y:
                print(f"{BLUE}  {END}", end="")
            else:
                print(f"{WHITE}  {END}", end="")
        print()
        time.sleep(0.1)


print("#4")
with open('sequence.txt') as file:
    true = sum(-10<=float(x)<=-5 for x in file)
    file.seek(0)
    false=sum(10>=float(x)>=5 for x in file)
    print(f'{true*100/(true+false)//1}%[{BLUE}{" "*(true//2)}{END}{RED}{" "*(false//2)}{END}]')
    print(f"{BLUE} {END} - от -10 до -5 \n{RED} {END} - от 5 до 10")
    print(true,false)