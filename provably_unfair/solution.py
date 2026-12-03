from hashlib import sha256
from pwn import *
from math import isqrt
context.log_level="debug"
crypto = remote("provablyunfair.challs.smdcyberchallenge.cybersecnatlab.it", 21337)
past_seeds=[]
status = None
def from_triple(p1, p2, p3, i=1):
    S = 7*i
    s = i
    bound = 15*s+3
    for d1 in range(-3*s-2, bound):
        for d2 in range(-3*s-2, bound):
            diff = d2-d1
            if diff == 0:
                continue
            r = 2*(S**2)-p3+2*p2-p1-4*s*d2
            if r % diff != 0:
                continue
            N =r//diff
            if N<=0:
                continue
            A=2*s
            B=-2*S*N
            C=N*(d1*N+2*s*d1-(S**2) + p2- p1) -2*s*p1
            desc=B*B -4*A*C
            if desc<0:
                continue
            root=isqrt(desc)
            if root*root!=desc:
                continue
            for sign in (1, -1):
                num = -B+sign*root
                if num%(2*A)!=0:
                    continue
                x=num//(2*A)
                if(0<=x<N and pow(x,2,N) == p1 and pow(x+S, 2, N+2*s) == p2 and pow(x+2*S, 2, N+4*s) == p3):
                    return (x+2*S,N+4*s)
    return None
def rec_status(past_seeds):
    m = len(past_seeds)
    for i in range (1, (m-1) // 2 +1):
        res = from_triple(past_seeds[-3], past_seeds[-2], past_seeds[-1], i)
        if res is not None:
            return res
    return None
def prediction(state):
    x, n = state
    x = (x+ 7) % n
    n+=2
    val = pow(x, 2, n)
    seed = val.to_bytes(128, "big")
    final = sha256(b""+seed).digest()
    num = (int.from_bytes(final, "big") // 37) % 37
    return (x, n), num
while True:
    line = crypto.recvline().decode()
    if "Crediti sufficienti" in line:
        log.success(line.strip())
        log.success(crypto.recvline().decode().strip())
        break
    if "Crediti disponibili:" in line:
        credits = int(line.split(":")[1].strip())
        if status is None:
            guess = 0
            bet = 1
        else: 
            status, guess = prediction(status)
            bet = credits
        crypto.sendlineafter(b"Numero (0-36): ", str(guess).encode())
        crypto.sendlineafter(b"Crediti da puntare: ", str(bet).encode())
        crypto.sendlineafter(b"Il tuo seed (hex): ", str("").encode())
        crypto.recvuntil(b"Verifica pure con il seed del broker: ")
        seed_hex= crypto.recvline().strip().decode()
        past_seeds.append(int(seed_hex, 16))
        if status is None and len(past_seeds)>=3:
            status = rec_status(past_seeds)
            if status is not None:
                log.info(f"Stato recuperato")

        
