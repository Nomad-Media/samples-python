from nomad_media_pip.src.nomad_sdk import Nomad_SDK
from config import config

nomad_sdk = Nomad_SDK(config)

import json

def get_content_definitions():
    try:
        CONTENT_MANAGEMENT_TYPE = input("Enter content management type: (1 for None, 2 for Data Selector, or 3 for Form Selector): ") if input("Do you want to add content management type (y/n): ") == "y" else None
        SORT_COLUMN = input("Enter sort column: ") if input("Do you want to add sort column (y/n): ") == "y" else None
        IS_DESC = input("Enter is desc: (True or False): ") if input("Do you want to add is desc (y/n): ") == "y" else None
        PAGE_INDEX = input("Enter page index: ") if input("Do you want to add page index (y/n): ") == "y" else None
        PAGE_SIZE = input("Enter page size: ") if input("Do you want to add page size (y/n): ") == "y" else None

        CONTENT_DEFINITIONS = nomad_sdk.get_content_definitions(CONTENT_MANAGEMENT_TYPE, SORT_COLUMN, 
            IS_DESC == "True", PAGE_INDEX, PAGE_SIZE)
        
        print(json.dumps(CONTENT_DEFINITIONS, indent=4))
    except Exception as e:
        print(f"Error: {e}")

def get_content_definition():
    try:
        CONTENT_DEFINITION_ID = input("Enter content definition id: ")

        CONTENT_DEFINITION = nomad_sdk.get_content_definition(CONTENT_DEFINITION_ID)
        
        print(json.dumps(CONTENT_DEFINITION, indent=4))
    except Exception as e:
        print(f"Error: {e}")

def create_content_definition():
    try:
        CONTENT_DEFINITION = nomad_sdk.create_content_definition()
        
        print(json.dumps(CONTENT_DEFINITION, indent=4))
    except Exception as e:
        print(f"Error: {e}")

def update_content_definition():
    try:
        CONTENT_DEFINITION_ID = input("Enter content definition id: ")
        NAME = input("Enter name: ") if input("Do you want to add name (y/n): ") == "y" else None
        CONTENT_FIELDS = json.loads(input("Enter content fields json: \n")) if input("Do you want to add content fields (y/n): ") == "y" else None
        CONTENT_DEFINITION_GROUP = input("Enter content definition group: (Custom Definitions, Forms, Layout, Navigation, Page Content, or System Definitions): ") if input("Do you want to add content definition group (y/n): ") == "y" else None
        CONTENT_DEFINITION_TYPE = input("Enter content definition type: (Asset List Content Type, Basic Content, Dynamic Module Content Type, Form Content Type, or Navigation Content Type): ") if input("Do you want to add content definition type (y/n): ") == "y" else None
        DISPLAY_FIELD = input("Enter display field: ") if input("Do you want to add display field (y/n): ") == "y" else None
        ROUTE_ITEM_NAME_FIELD = input("Enter route item name field: ") if input("Do you want to add route item name field (y/n): ") == "y" else None
        SECURITY_GROUPS = input("Enter security groups (separate by commas): ").split(",") if input("Do you want to add security groups (y/n): ") == "y" else None
        SYSTEM_ROLES = input("Enter system roles (separate by commas): ").split(",") if input("Do you want to add system roles (y/n): ") == "y" else None
        INCLUDE_IN_TAGS = input("Enter include in tags: (True or False): ") == "True" if input("Do you want to add include in tags (y/n): ") == "y" else None
        INDEX_CONTENT = input("Enter index content: (True or False): ") == "True" if input("Do you want to add index content (y/n): ") == "y" else None

        CONTENT_DEFINITION = nomad_sdk.update_content_definition(CONTENT_DEFINITION_ID, NAME, CONTENT_FIELDS,
            CONTENT_DEFINITION_GROUP, CONTENT_DEFINITION_TYPE, DISPLAY_FIELD, ROUTE_ITEM_NAME_FIELD,
            SECURITY_GROUPS, SYSTEM_ROLES, INCLUDE_IN_TAGS, INDEX_CONTENT)
        
        print(json.dumps(CONTENT_DEFINITION, indent=4))
    except Exception as e:
        print(f"Error: {e}")

def delete_content_definition():
    try:
        CONTENT_DEFINITION_ID = input("Enter content definition id: ")

        CONTENT_DEFINITION = nomad_sdk.delete_content_definition(CONTENT_DEFINITION_ID)
        
        print(json.dumps(CONTENT_DEFINITION, indent=4))
    except Exception as e:
        print(f"Error: {e}")

FUNCTIONS = {
    "1": get_content_definitions,
    "2": get_content_definition,
    "3": create_content_definition,
    "4": update_content_definition,
    "5": delete_content_definition
}

if __name__ == "__main__":
    print("Which function do you want to run?")
    for key, value in FUNCTIONS.items():
        print(f"{key}: {value.__name__}")

    while True:
        USER_INPUT = input("Enter the number of the function you want to run: ")

        if USER_INPUT in FUNCTIONS:
            FUNCTIONS[USER_INPUT]()
            break
        else:
            print("Invalid input")

