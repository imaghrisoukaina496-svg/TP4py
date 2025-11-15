from abc import ABC, abstractmethod

class Paiement(ABC):
    def __init__(self, montant: float):
        if montant <= 0:
            raise ValueError("Le montant doit être strictement positif.")
        self._montant = montant 

    @abstractmethod
    def payer(self) -> str:
        pass

class CarteBancaire(Paiement):
    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        self.numero = numero.replace(" ", "")
        self.cvv = cvv

        if not self._verifier_luhn():
            raise ValueError("Numero de carte invalide (test Luhn).")

    def _verifier_luhn(self) -> bool:
        digits = [int(x) for x in self.numero if x.isdigit()]
        checksum = 0
        reverse = digits[::-1]

        for i, d in enumerate(reverse):
            if i % 2 == 1:
                d = d * 2
                if d > 9:
                    d -= 9
            checksum += d

        return checksum % 10 == 0

    def payer(self) -> str:
        return f"[CB] Paiement de {self._montant:.2f} euro effectue avec la carte se terminant par {self.numero[-4:]}"
    
class PayPal(Paiement):
    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        self.email = email
        self.token = token

    def payer(self) -> str:
        return f"[PayPal] Paiement de {self._montant:.2f} euro envoye via le compte {self.email}"
    
class Crypto(Paiement):
    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        self.wallet_id = wallet_id
        self.reseau = reseau.upper()

    def payer(self) -> str:
        return f"[Crypto-{self.reseau}] Transfert de {self._montant:.4f} effectue vers le wallet {self.wallet_id}"


def traiter_paiements(liste):
    for p in liste:
        confirmation = p.payer()
        print(confirmation)


if __name__ == "__main__":
    paiements = [
        CarteBancaire(50.0, "4539 1488 0343 6467", "123"),  
        CarteBancaire(120.0, "4556 7375 8689 9855", "890"),
        PayPal(30.0, "alice@example.com", "tok123"),
        PayPal(75.5, "bob@example.com", "tok456"),
        Crypto(0.0025, "walletABC123", "BTC"),
        Crypto(0.15, "walletXYZ456", "ETH")
    ]

    traiter_paiements(paiements)

