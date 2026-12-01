from nomad_media_pip.src.nomad_sdk import Nomad_SDK
from config import config

nomad_sdk = Nomad_SDK(config)

import json

def get_input(prompt):
    return input(f"Enter {prompt}: ") if input(f"Do you want to add {prompt} (y/n): ") == "y" else None

def get_user():
    try:
        print(json.dumps(nomad_sdk.get_user(), indent=4))
    except:
        raise Exception()

def update_user():
    try:
        ADDRESS = get_input("Enter new address")
        ADDRESS2 = get_input("Enter new second address")
        CITY = get_input("Enter new city")
        COUNTRY = get_input("Enter new country")
        FIRST_NAME = get_input("Enter new first name")
        LAST_NAME = get_input("Enter new last name")
        ORGANIZATION = get_input("Enter new organization")
        PHONE_NUMBER = get_input("Enter new phone number")
        PHONE_EXT = get_input("Enter new phone extention")
        POSTAL_CODE = get_input("Enter new postal code")
        STATE = get_input("Enter new state")

        print("Updating user")
        INFO = nomad_sdk.update_user(ADDRESS, ADDRESS2, CITY, COUNTRY, FIRST_NAME, LAST_NAME, \
                           ORGANIZATION, PHONE_NUMBER, PHONE_EXT, POSTAL_CODE, STATE)
        
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()

def change_email():
    try:
        EMAIL = input("Enter your new email: ")

        print("Changing email")
        nomad_sdk.change_email(EMAIL)
        print("Email changed")
    except:
        raise Exception()

def change_password():
    try:
        NEW_PASSWORD = input("Enter your new password: ")

        print("Changing password")
        nomad_sdk.change_password(NEW_PASSWORD)
        print("Password changed")
    except:
        raise Exception()

if __name__ == "__main__":
    while True:
        print("Do you want to update the user, change your email or password, or quit: ")
        USER_INPUT = input("Enter get for get user, user for update user, email for change email, password for change password, and exit to quit: ")
        if USER_INPUT == "get":
            get_user()
        elif USER_INPUT == "user":
            update_user()
        elif USER_INPUT == "email":
            change_email()
        elif USER_INPUT == "password":
            change_password()
        elif USER_INPUT == "exit":
            break
        else:
            print("Input invalid")