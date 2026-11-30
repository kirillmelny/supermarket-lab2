class Discount:
    def __init__(self, code, percent, min_total, active, description):
        self.code = code
        self.percent = percent
        self.min_total = min_total
        self.active = active
        self.description = description

    def is_valid(self, user_code, total):
        return (
            self.active
            and self.code == user_code
            and total >= self.min_total
        )

    def apply(self, total):
        return total * (1 - self.percent / 100)
