from account import Account
from home import Home
from portfolio import Portfolio
import matplotlib.pyplot as plt

def plot_scenario1():
    # initialize the evolver
    folio = Portfolio()
    # initialize assets
    ## savings
    savings = Account('savings', init_balance=0., interest_rate=3.5, compound_rate=1/12)
    savings.set_yearly_investment(50_000)
    folio.add_asset(savings)
    ## stocks
    stocks = Account('stocks', init_balance=0., interest_rate=10., compound_rate=1.)
    stocks.set_yearly_investment(40_000)
    folio.add_asset(stocks)
    # evolve 2 years
    folio.evolve(num_years=2)
    # buy a home
    savings.change_balance(-80_000)
    home = Home(init_value=400_000, init_equity=80_000)
    folio.add_asset(home)
    # readjust
    stocks.set_yearly_investment(40_000)
    savings.set_yearly_investment(0.)
    # evolve 8 more years
    folio.evolve(num_years=10)
    # plot
    for name,history in folio.get_asset_history().items():
        plt.plot(history, label=name, ls='solid')
    plt.plot(folio.get_net_worth_history(), label='net', ls='solid')

def plot_scenario2():
    # initialize the evolver
    folio = Portfolio()
    # initialize assets
    ## stocks
    stocks = Account('stocks', init_balance=0., interest_rate=10., compound_rate=1.)
    stocks.set_yearly_investment(90_000)
    folio.add_asset(stocks)
    # evolve 2 years
    folio.evolve(num_years=2)
    # readjust
    stocks.set_yearly_investment(40_000)
    # evolve 8 more years
    folio.evolve(num_years=10)
    # plot
    for name,history in folio.get_asset_history().items():
        plt.plot(history, label=name, ls='dotted')
    plt.plot(folio.get_net_worth_history(), label='net', ls='dotted')

plot_scenario1()
plot_scenario2()
plt.legend()
plt.show()
