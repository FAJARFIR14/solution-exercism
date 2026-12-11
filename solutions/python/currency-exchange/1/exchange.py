def exchange_money(budget, exchange_rate):
    """Calculate estimated value after exchange."""
    return budget / exchange_rate


def get_change(budget, exchanging_value):
    """Calculate the remaining amount of money (change)."""
    return budget - exchanging_value


def get_value_of_bills(denomination, number_of_bills):
    """Calculate the total value of bills."""
    return denomination * number_of_bills


def get_number_of_bills(amount, denomination):
    """Calculate the number of bills you can receive."""
    return int(amount // denomination)


def get_leftover_of_bills(amount, denomination):
    """Calculate the leftover amount of money after receiving maximum bills."""
    return amount % denomination


def exchangeable_value(budget, exchange_rate, spread, denomination):
    """Calculate the maximum value of the new currency after spread."""
    actual_exchange_rate = exchange_rate * (1 + spread / 100)
    exchange_amount = budget / actual_exchange_rate
    return int(exchange_amount // denomination) * denomination
