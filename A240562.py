from sage.math import *
from tqdm import tqdm
import multiprocessing

def trib(upper_limit):
    a, b, c=0, 0, 1
    for k in range(1, upper_limit+1):
        a, b, c=b, c, a+b+c
        yield c

def check_square_trib(upper_limit):
    ls=[]
    for k in trib(upper_limit):
        if k.is_square():
            ls.append(sqrt(k))
        return ls
