class soda:
    def __init__(self, d):
        self.d = d
    def show(self):
        if isinstance(self.d, str):
            print(f"Газировка с {self.d}")
        else:
            print("Обычная газировка")
h=soda("malina")
a=soda(12)
h.show()
a.show()