import sys, os
sys.path.append(os.path.realpath('./nomad-samples'))

from nomad_media_pip.src.nomad_sdk import Nomad_SDK
from config import config

nomad_sdk = Nomad_SDK(config)

import json

def get_content_security_attribute():
    CONTENT_SECURITY_ATTRIBUTES = ["Undefined", "Guest", "Demo"]
    while True:
        CONTENT_SECURITY_ATTRIBUTE = input(f"Enter the content security attribute ({', '.join(CONTENT_SECURITY_ATTRIBUTES)}): ")
        if CONTENT_SECURITY_ATTRIBUTE in CONTENT_SECURITY_ATTRIBUTES:
            return CONTENT_SECURITY_ATTRIBUTE
        print("Invalid content security attribute")

def guest_invite():
    try:
        CONTENT_ID = input("Enter the content id: ") if input("Do you want to enter a content id? (y/n): ") == "y" else None
        CONTENT_DEFINITION_ID = input("Enter the content definition id: ") if input("Do you want to enter a content definition id? (y/n): ") == "y" else None
        EMAILS = [email.strip() for email in input("Enter the emails (separated by comma): ").split(",") if email.strip() != ""]
        CONTENT_SECURITY_ATTRIBUTE = get_content_security_attribute()
        USER_ID = input("Enter the user id: ") if input("Do you want to enter a user id? (y/n): ") == "y" else None

        print(json.dumps(nomad_sdk.guest_invite(CONTENT_ID, CONTENT_DEFINITION_ID, EMAILS, CONTENT_SECURITY_ATTRIBUTE, USER_ID), indent=4))
    except Exception as e:
        print(e)

def register_guest():
    try:
        EMAIL = input("Enter the email: ")
        FIRST_NAME = input("Enter the first name: ")
        LAST_NAME = input("Enter the last name: ")
        PASSWORD = input("Enter the password: ")
        PROPERTIES = json.loads(input("Enter the properties json: \n")) if input("Do you want to enter properties? (y/n): ") == "y" else None

        print(json.dumps(nomad_sdk.register_guest(EMAIL, FIRST_NAME, LAST_NAME, PASSWORD, PROPERTIES), indent=4))
    except Exception as e:
        print(e)

def remove_guest():
    try:
        CONTENT_ID = input("Enter the content id: ") if input("Do you want to enter a content id? (y/n): ") == "y" else None
        CONTENT_DEFINITION_ID = input("Enter the content definition id: ") if input("Do you want to enter a content definition id? (y/n): ") == "y" else None
        EMAILS = [email.strip() for email in input("Enter the emails (separated by comma): ").split(",") if email.strip() != ""]
        CONTENT_SECURITY_ATTRIBUTE = get_content_security_attribute()
        USER_ID = input("Enter the user id: ") if input("Do you want to enter a user id? (y/n): ") == "y" else None

        print(json.dumps(nomad_sdk.remove_guest(CONTENT_ID, CONTENT_DEFINITION_ID, EMAILS, CONTENT_SECURITY_ATTRIBUTE, USER_ID), indent=4))
    except Exception as e:
        print(e)

functions = {
    "1": guest_invite,
    "2": register_guest,
    "3": remove_guest
}

if __name__ == "__main__":
    print("Which function do you want to run?")
    for key, value in functions.items():
        print(f"{key}: {value.__name__}")

    while True:
        USER_INPUT = input("Enter the number of the function you want to run: ")

        if USER_INPUT in functions:
            functions[USER_INPUT]()
            break
        else:
            print("Invalid input")
