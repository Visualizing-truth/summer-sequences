from sage.all import *
from tqdm import tqdm


def f(N):
    r = QQ(1)/2
    A= dict()
    for i in range(1, N+1):
        print(f"Started computing index: {i}")
        if i==1:
            a=set()
            a.add(r)
            A[i]=a
        else:
            b=set()
            for k in tqdm(range(1, i),
                          desc=f"k loop for i={i}",
                          leave=False):
                # to_be_added=A[k]*A[n-k]
                for s in A[k]:
                    for t in A[i-k]:
                        b.add((s**t))
            A[i]=b
                
    return A

def compute_next(N, A):
    b=set()
    for k in tqdm(range(1, N+1), desc=f"k loop for i={i}", leave=False):
        for s in A[k]:
            for t in A[N+1-k]:
                b.add(s**t)
    return b
