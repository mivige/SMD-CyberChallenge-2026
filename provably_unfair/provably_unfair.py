#! /usr/bin/env python3

from Crypto.Util.number import getPrime
from secrets import randbelow
from hashlib import sha256
import os

flag = os.getenv("FLAG", "SMDCC{redacted}")

LOT_PRICE = 10**14


class RNG:
    def __init__(self, nbits):
        p = getPrime(nbits//2)
        q = getPrime(nbits//2)
        self.a = 1
        self.b = 7
        self.n = p*q
        self.x = randbelow(self.n)

    def next(self):
        self.x = (self.a*self.x + self.b) % self.n
        self.n += 2
        return pow(self.x, 2, self.n)


class BrokerLotto:
    def __init__(self):
        self.rng = RNG(1024)
        self.credits = 10

    def negotiate_seed(self):
        self.server_seed = self.rng.next().to_bytes(128, "big")
        print(f"Impegno del broker: {sha256(self.server_seed).hexdigest()}")
        self.player_seed = bytes.fromhex(input("Il tuo seed (hex): "))
        self.final_seed = sha256(self.player_seed + self.server_seed).digest()

    def play_round(self):
        print(f"Nuova estrazione aperta! Crediti disponibili: {self.credits}")
        player_number = int(input("Numero (0-36): "))
        amount = int(input("Crediti da puntare: "))
        if not (1 <= amount <= self.credits):
            print("Non puoi puntare più crediti di quanti ne hai!")
            exit(1)
        self.negotiate_seed()
        self.next_number = int.from_bytes(self.final_seed, "big")
        self.next_number -= self.next_number % 37
        self.next_number //= 37
        self.next_number = self.next_number % 37
        print("Numero estratto:", self.next_number)
        print("Verifica pure con il seed del broker:", self.server_seed.hex())
        if self.next_number == player_number:
            print("Hai vinto!")
            self.credits += amount * 36
            if self.credits >= LOT_PRICE:
                print("Crediti sufficienti: lotto \"CJTF FLAD-404 - credenziali complete\" acquistato.")
                print(flag)
                exit(0)
        else:
            print("Hai perso :(")
            self.credits -= amount
            if self.credits <= 0:
                print("Crediti esauriti. Il tuo account è stato bannato dal forum.")
                exit(1)


print("=== BlackMarket Exchange :: Lotto del Broker ===")
print("Offerto da SilentBroker Network. Estrazioni certificate provably fair.")
print(f"Lotto in vetrina: \"CJTF FLAD-404 - credenziali complete\" - prezzo {LOT_PRICE} crediti")
print()

game = BrokerLotto()
while True:
    game.play_round()
