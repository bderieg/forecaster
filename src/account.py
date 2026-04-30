import numpy as np

class Account:

    def __init__(self, name, init_balance=0., interest_rate=3., compound_rate=1., yearly_investment=0.):
        self.name = name
        self.balance = init_balance
        self.interest_rate = interest_rate/100.
        self.compound_rate = compound_rate
        self.age = 0
        self.yearly_investment = yearly_investment

    def get_name(self):
        return self.name

    def change_balance(self, amount):
        self.balance += amount

    def set_yearly_investment(self, amount):
        self.yearly_investment = amount

    def step_one_year(self):
        # calculate the interest rate and investment per compound period
        ## interest
        period_rate = self.interest_rate*self.compound_rate
        ## investment
        period_investment = self.yearly_investment*self.compound_rate
        # age
        self.age += 1
        # calculate new balances at end of year
        for ss in np.linspace(0., 1., int(1./self.compound_rate)):
            self.balance += period_investment
            self.balance *= 1.+period_rate

    def get_value(self):
        return self.balance
