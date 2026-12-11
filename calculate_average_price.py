from total_sum import calculate_total



def calculate_average(prices):
    """Calculate the average product price."""
    if not prices:
        return 0


    total=calculate_total(prices)
    return total/len(prices)