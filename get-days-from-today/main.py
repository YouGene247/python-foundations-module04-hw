import datetime as dt
import sys


def get_user_date():

    while True:
        
        try: 
            user_date = input("Please enter date in format YYYY-MM-DD, ex. 2026-04-24: ") 
            return dt.datetime.strptime(user_date, "%Y-%m-%d").date()
        
        except KeyboardInterrupt:
            print("\nKeyboard interrupt detected")
            reply = input("Do you want to quit program?: Please type 'yes' or 'no'. Any other input will quit the program: ").lower()
            match reply:
                case 'y' | 'yes':
                    sys.exit("Bye!")
                case 'n' | 'no':
                    get_user_date()
                case _:    
                    sys.exit("Bye!")
            
        
        except Exception as e:
            print(f"Failed to convert user input into datetime")
            print(f"Error: {e}")
            
  
    
def get_days_from_today(user_date) -> int:

    today = dt.date.today()
    
    try:
        datediff = user_date - today
        return datediff.days
    
    
    except Exception as e:
        print(f"Couldn't calculate datediff")
        print(f"Error:{e}")


def main():
    datediff = get_days_from_today(user_date=get_user_date())
    print(datediff)
    return datediff

if __name__ == "__main__":
    main()