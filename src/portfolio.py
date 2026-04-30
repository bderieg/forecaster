import numpy as np

class Portfolio:

    def __init__(self):
        self.year = 0
        self.assets = []  # a list of account objects
        self.asset_value_history = {}

    def add_asset(self, a):
        self.assets.append(a)
        if self.year >= 2:
            self.asset_value_history[a.get_name()] = np.zeros(self.year)
        elif self.year == 1:
            self.asset_value_history[a.get_name()] = np.array([0.])
        else:
            self.asset_value_history[a.get_name()] = np.array([])

    def get_assets(self):
        return self.assets

    def get_asset_history(self):
        return self.asset_value_history

    def get_net_worth(self):
        net_worth = 0.
        for aa in self.assets:
            net_worth += aa.get_value()
        return net_worth

    def get_net_worth_history(self):
        net_worth_history = np.zeros(self.year)
        for name,history in self.asset_value_history.items():
            net_worth_history += history
        return net_worth_history

    def evolve(self, num_years=1):
        for yy in range(num_years):
            for aa in self.assets:
                # record history
                self.asset_value_history[aa.get_name()] = np.append(self.asset_value_history[aa.get_name()], aa.get_value())
                # step assets
                aa.step_one_year()
            # step year
            self.year += 1
