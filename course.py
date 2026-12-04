# Assignment Python Workshoppppppppppppppp

def get_total(sales):
    return sum(sales)

def get_average(sales):
    return sum(sales) / len(sales)

def get_max(sales):
    return max(sales)

def get_min(sales):
    return min(sales)

sales_list = []
sales_dict = {}
day = 1

while True:
    user_input = input(f"Enter sales for Day {day} (negative number to stop): ")

    try:
        amount = float(user_input)
    except ValueError:
        print("Invalid input! Please enter a number.")
        continue

    if amount < 0:
        break
    sales_list.append(amount)
    sales_dict[day] = amount
    day += 1

print("\nSales List:", sales_list)
print("Sales Dictionary:", sales_dict)

if len(sales_list) > 0:
    print("Total Sales:", get_total(sales_list))
    print("Average Sales:", get_average(sales_list))
    print("Maximum Sale:", get_max(sales_list))
    print("Minimum Sale:", get_min(sales_list))
else:
    print("No valid sales entered.")