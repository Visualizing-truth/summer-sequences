from sage.all import *
from tqdm import tqdm
x=478

def sum_digits(num):
    s=list(num)
    print()


def find_next(upper_limit):
    ls=[100]
    for k in tqdm(range(1, upper_limit), desc="processing", unit="its"):
        power_of_5=5**k
        dist_to_pi=abs(sum(power_of_5.digits())/k-pi.n())
        if dist_to_pi<ls[-1]:
            ls.append(dist_to_pi)
            print(k)
    return ls