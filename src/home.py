class Home:

    def __init__(self, init_value, init_equity, appreciation_rate=3., mortgage_rate=7., mortgage_length=30., tax_rate=1., extra_yearly_payment=0., name="home"):
        self.value = init_value
        self.appreciation_rate = appreciation_rate/100.
        self.mortgage_rate = mortgage_rate / 100.
        self.tax_rate = tax_rate/100.
        self.extra_monthly_payment = extra_yearly_payment/12.
        self.name = name
        self.loan = init_value - init_equity
        self.monthly_insurance = 0.
        self.monthly_taxes = 0.
        self.monthly_payment = self.calc_monthly_payment(mortgage_length)
        self.interest_paid = 0.
        self.age = 0.

    def get_name(self):
        return self.name

    def step_one_year(self):
        # make house payments
        for mm in range(12):
            # normal payment
            interest = self.loan*self.mortgage_rate/12.
            self.interest_paid += interest
            principal = self.monthly_payment - interest - self.monthly_insurance - self.monthly_taxes
            self.loan -= principal
            # extra payment
            self.loan -= self.extra_monthly_payment
        # appreciate
        self.value *= 1.+self.appreciation_rate
        # recalculate taxes and insurance
        self.monthly_insurance = 0.00375/12. * self.value  # a good estimate
        self.monthly_taxes = self.tax_rate*self.value / 12.
        self.monthly_payment = self.pandi + self.monthly_insurance + self.monthly_taxes
        # step age
        self.age += 1
        print(self.age, self.loan)

    def get_equity(self):
        return self.value - self.loan

    def get_value(self):
        return self.get_equity()

    def get_monthly_payment(self):
        return self.monthly_payment

    def set_extra_yearly_payment(self, amount):
        self.extra_monthly_payment = amount/12.

    def calc_monthly_payment(self, years_length=30.):
        monthly_interest = self.mortgage_rate/12.
        num_payments = years_length*12.
        self.pandi = self.loan * ( monthly_interest*(1.+monthly_interest)**num_payments ) / ( (1.+monthly_interest)**num_payments-1. )
        self.monthly_insurance = 0.00375/12. * self.value  # a good estimate
        self.monthly_taxes = self.tax_rate*self.value / 12.
        return self.pandi + self.monthly_insurance + self.monthly_taxes
