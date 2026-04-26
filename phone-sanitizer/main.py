import re

raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]


#expected format +380501234567

def normalize_phone(phone: str) -> str:
 
    result = re.sub("\D", "", phone)
    
    if not result.startswith("38"):
        return "+38" + result
   
    return "+" + result



sanitized_numbers = [normalize_phone(num) for num in raw_numbers]

print(sanitized_numbers)