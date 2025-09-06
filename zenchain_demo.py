# ZenChain Demo Project
# Author: mdnaime11

class ZenChainTransaction:
    def __init__(self, sender, receiver, amount):
        self.sender = sender
        self.receiver = receiver
        self.amount = amount

    def show_transaction(self):
        return f"{self.sender} sent {self.amount} ZCX to {self.receiver}"

# Demo run
tx1 = ZenChainTransaction("Alice", "Bob", 50)
tx2 = ZenChainTransaction("Naime", "ZenChain", 100)

print(tx1.show_transaction())
print(tx2.show_transaction())
