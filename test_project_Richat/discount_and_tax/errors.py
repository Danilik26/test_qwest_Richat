
class BaseExeptionForDiscountAndTax(Exception):
    def __init__(self, *args, **kwargs):
        self.dis_or_tax = kwargs["dis_or_tax"]
        self.mor_or_less = kwargs["mor_or_less"]
        self.meaning = kwargs["meaning"]

    def __str__(self):
        return f"{self.dis_or_tax} {self.mor_or_less} than {self.meaning}"


class DiscountErrorMore100(BaseExeptionForDiscountAndTax):
    def __init__(self, dis_or_tax: str = "Discount", mor_or_less: str = "more", meaning: int = 100):
        super().__init__(dis_or_tax = dis_or_tax, mor_or_less = mor_or_less, meaning = meaning)
    

class DiscountErrorLess0(BaseExeptionForDiscountAndTax):
    def __init__(self, dis_or_tax: str = "Discount", mor_or_less: str = "less", meaning: int = 0):
        super().__init__(dis_or_tax = dis_or_tax, mor_or_less = mor_or_less, meaning = meaning)
    

class TaxErrorMore100(BaseExeptionForDiscountAndTax):
    def __init__(self, dis_or_tax: str = "Tax", mor_or_less: str = "more", meaning: int = 100):
        super().__init__(dis_or_tax = dis_or_tax, mor_or_less = mor_or_less, meaning = meaning)


class TaxErrorLes0(BaseExeptionForDiscountAndTax):
    def __init__(self, dis_or_tax: str = "Tax", mor_or_less: str = "more", meaning: int = 100):
        super().__init__(dis_or_tax = dis_or_tax, mor_or_less = mor_or_less, meaning = meaning)