import requests
import redis

r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

api_url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(api_url)

if response.status_code == 200:
    users = response.json()
    print("داده‌های API دریافت شد.")
else:
    print("خطا در دریافت داده‌ها")
    users = []

for user in users:
    user_id = user['id']
    user_key = f"user:{user_id}"
    user_data = {
        "name": user["name"],
        "username": user["username"],
        "email": user["email"],
        "phone": user["phone"]
    }
    r.hset(user_key, mapping=user_data)
print("داده‌های مهم کاربران در Redis ذخیره شد.")

print("\nداده‌های ذخیره شده در Redis:")
for user in users:
    user_id = user['id']
    user_key = f"user:{user_id}"
    stored_user = r.hgetall(user_key)
    print(f"ID: {user_id}, Name: {stored_user.get('name')}, "
          f"Username: {stored_user.get('username')}, Email: {stored_user.get('email')}, "
          f"Phone: {stored_user.get('phone')}")
