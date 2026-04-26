import datetime as dt

users = [
    {"name": "John Doe", "birthday": "2026.05.03"},
    {"name": "Derek Dangus", "birthday": "2026.04.28"},
    {"name": "Jane Smith", "birthday": "1990.01.27"},
    {"name": "Jack Jackson", "birthday": "2026.11.24"},
]


def get_upcoming_birthdays(users: list) -> list:
    
    users_to_congratulate = []
    
    today = dt.date.today()
    
    future_date = today + dt.timedelta(days=7)
    
    
    for user in users:
        user_birthday = dt.datetime.strptime(user["birthday"],"%Y.%m.%d").date()
        if user_birthday >= today and user_birthday <= future_date:
            users_to_congratulate.append(user)

    def define_when_to_congraturate(users_to_congratulate: list) -> list:
        for user in users_to_congratulate:
            
            birthday_date = dt.datetime.strptime(user["birthday"], "%Y.%m.%d").date()
            birthday_weekday = dt.datetime.strptime(user["birthday"], "%Y.%m.%d").isoweekday()
            
            user["is_weekend"] = False if birthday_weekday < 6 else True
            
            if birthday_weekday < 6:
                user["congratulation_date"] = f"{birthday_date:%Y.%m.%d}"
                
            elif birthday_weekday == 6:
                user["congratulation_date"] = f"{birthday_date + dt.timedelta(days=2):%Y.%m.%d}"
                
            elif birthday_weekday == 7:
                user["congratulation_date"] = f"{birthday_date + dt.timedelta(days=1):%Y.%m.%d}"
        
        if not users_to_congratulate:
            print('No birthdays this week!')
        
    define_when_to_congraturate(users_to_congratulate)
        
    return users_to_congratulate

upcoming_birthdays = get_upcoming_birthdays(users)
print("Список привітань на цьому тижні:", upcoming_birthdays)