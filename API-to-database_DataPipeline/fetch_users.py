import requests

def fetch(users):
    # Task 1
    # Fetch data --> Retrive JSON data from Public API using Python
    cleaned_users = []
    for user in users:
        if user['email'] and user['name']:
            cleaned_users.append({"id":user["id"],"name":user["name"],"email":user["email"]})
    return cleaned_users

def data_validation(users):
    # Task 2
    # Data validation --> check the data quality and handle the missing or invalid values
    cleaned_users = []
    for user in users:
        if not isinstance(user,dict):
            continue
        try:
            user_id = int(user.get("id"))
        except (TypeError, ValueError):
            continue
        name = user.get("name")
        email = user.get("email")
        if(
                    isinstance(user, dict)          # reord in dictionary
                and isinstance(user_id,int)         # id key exist and is int
                and isinstance(name, str)           # name key exist and is str
                and isinstance(email, str)          # email key exists and is str
                and name.strip()
                and email.strip()
        ):
            cleaned_users.append(
                    {
                        "id":user["id"],
                        "name":user["name"],
                        "email":user["email"]
                    }
                )
    return cleaned_users


if __name__ =="__main__":
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)
    print("Status Code:", response.status_code)
    users = response.json()
    # test data
    test_users = [
        {"id": 1, "name": "Alice", "email": "alice@example.com"},
        {"id": 2, "name": "", "email": "bob@example.com"},
        {"id": 3, "name": "Charlie", "email": ""},
        {"id": 4, "name": "David", "email": "david@example.com"},
        {"id": 5, "email": "eva@example.com"},
        {"id": 6, "name": "Frank", "email": "   "},
        {"id": "7", "name": "George", "email": "george@example.com"},
        {"id": "abc", "name": "Harry", "email": "harry@example.com"},
        {"id": None, "name": "Ivy", "email": "ivy@example.com"}
    ]
    # print(json.dumps(users, indent=4))
    # fetch(users)
    print(data_validation(test_users))
