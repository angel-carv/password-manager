import hashlib
import requests

def check_password(password):
    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    #uses k-anonymity
    prefix, suffix = sha1[:5], sha1[5:]
    
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    response = requests.get(url)
  #  print(response.text)
    #create list from raw data
    for line in response.text.splitlines():
        hash_suffix, count = line.split(':')
        if hash_suffix == suffix:
            return int(count)
    
    return 0
print("Check your if your passwords been compromised")
user_password = input("Enter password:")
result = check_password(user_password)
if result > 0:
    print(f"Found {result:,} times in breaches!")
else:
    print("Not found!")