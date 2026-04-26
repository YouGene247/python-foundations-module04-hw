import random

def get_lottery_conditions() -> list:
    try:    
        user_input = input("Enter comma-separated integer values in order: min_val,max_val,quantity. Example: '1,49,6' :").split(",")
        lottery_conditions = [int(x.strip()) for x in user_input]
  
        if len(lottery_conditions) < 3:
            print(f"Expected 3 arguments. {len(lottery_conditions)} given.")
            return []
        
        return lottery_conditions

    except ValueError:
        print("Unexpected input, please stick to format: comma-separated integer values in order.")
        return []
        
    except Exception as e:
        print(f"Exception occurred: {e}")
        return []
    

def validate_lottery_conditions(lottery_conditions):

    min_val = lottery_conditions[0]
    max_val = lottery_conditions[1]
    quantity = lottery_conditions[2]

    match min_val:
        case a if min_val < 1:
            print(f"'min_val' cannot be less than 1. Given: {min_val}")
            return []
        case b if min_val >= max_val:
            print(f"'min_val' cannot be greater or equal to 'max_val'. Given: {min_val}")
            return []
    
    match max_val:
        case c if max_val > 1000:
            print(f"Unexpected value for 'min_val': {max_val}")
            return []
        case d if max_val <= min_val:
            print(f"'max_val' cannot be less or equal to 'min_val'. Given: {max_val}")
            return []
    
    match quantity:
        case e if quantity <= min_val:
            print(f"'quantity' cannot be less or equal to 'min_val'. Given: {quantity}")
            return []
        case f if quantity >= max_val:
            print(f"'quantity' cannot be greater or equal to 'max_val'. Given: {quantity}")
            return []
        

    return True

def get_numbers_ticket(min_val,max_val,quantity):
    tickets = random.sample(range(min_val,max_val+1), k=quantity)
    tickets.sort()

    print(tickets)
    return tickets


def main():

    print("""Hello! Please set boundaries for lottery.
    Enter comma-separated integer values in order: min_val,max_val,quantity.
    Allowed limits: min_val: 1, max_val: 1000 \n""")

    try:
        lottery_conditions = get_lottery_conditions()
        print(f"Lottery conditions: {lottery_conditions}")

        is_valid = validate_lottery_conditions(lottery_conditions)
        print(f"Lottery conditions are: {is_valid}")

        if is_valid:
            get_numbers_ticket(min_val=lottery_conditions[0],max_val=lottery_conditions[1],quantity=lottery_conditions[2])

    except Exception as e:
        print(f"Exception occurred: {e}")

if __name__ == "__main__":
    main()