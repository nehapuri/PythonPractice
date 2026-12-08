import requests
import json

def main():
    url = "https://jsonplaceholder.typicode.com/users"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        users = response.json()

    except requests.exceptions.RequestException as e:
        print("API request failed ", e)
        return

    print("Status Code: \n", response.status_code)
    print("Starting the pipeline...\n")

    valid_users, rejected_users = data_validation(users)
    transformed_users = transform_users(valid_users)
    filename = "transformed_users.json"
    save_to_json(transformed_users, filename)

    print(filename, " is saved and pipeline is completed successfully.")

def reject_users(user, rejected_users, reason):
    rejected_users.append({
        "record": user,
        "reason": reason
    })


def add_valid_user(user, valid_users, user_id):
    valid_users.append({
        "id": user_id,
        "name": user.get("name").strip(),
        "email": user.get("email").strip()
    })

def data_validation(users):
    # Task 2
    # Data validation --> check the data quality and handle the missing or invalid values
    rejected_users = []
    valid_users = []
    for user in users:

        if not isinstance(user, dict):
            reject_users(user, rejected_users, "Invalid record format")
            continue

        try:
            user_id = int(user.get("id"))
        except (TypeError, ValueError):
            reject_users(user, rejected_users, "Invalid or missing ID")
            continue

        name = user.get("name")
        email = user.get("email")

        if not isinstance(name, str) or not name.strip():
            reject_users(user, rejected_users, "Missing or empty name")
            continue

        if not isinstance(email, str) or not email.strip():
            reject_users(user, rejected_users, "Missing or empty email")
            continue

        add_valid_user(user, valid_users, user_id)
        print(f"Total records received: {len(users)}")
        print(f"Valid records: {len(valid_users)}")
        print(f"Rejected records: {len(rejected_users)}")

    return valid_users, rejected_users

def transform_users(users):
    transformed_users = []
    print("Transforming users...")

    for user in users:
           transformed_users.append({
                "id": user["id"],
                "name": user["name"],
                "email": user["email"],
                "email_domain" : user["email"].split("@")[1]
            })
    return transformed_users

def save_to_json(users, filename):
    with open(filename, 'w') as outfile:
        json.dump(users, outfile, indent=4)

if __name__ =="__main__":
    main()