from nomad_media_pip.src.nomad_sdk import Nomad_SDK
from config import config

nomad_sdk = Nomad_SDK(config)

import json

def clear_server_cache():
    try:
        nomad_sdk.clear_server_cache()
    except:
        raise Exception()
    
def get_config():
    try:
        config_types = {"Admin": 1, "Lambda": 2, "Groundtruth": 3}

        CONFIG_TYPE_NAME = input("Enter config type (Admin, Lambda, Groundtruth) (press enter to skip): ")
        CONFIG_TYPE = config_types.get(CONFIG_TYPE_NAME)

        if CONFIG_TYPE is None and CONFIG_TYPE_NAME != "":
            print(f"Invalid config type: {CONFIG_TYPE_NAME}")
            return

        CONFIG = nomad_sdk.get_config(CONFIG_TYPE)

        print(json.dumps(CONFIG, indent=4))
    except:
        raise Exception()
    
def get_server_time():
    try:
        SERVER_TIME = nomad_sdk.get_server_time()

        print(json.dumps(SERVER_TIME, indent=4))
    except:
        raise Exception()
    
def misc_functions():
    try:
        URL_PATH = input("Enter the url path (e.g. lookup/117): ")
        METHOD = input("Enter the method (GET, POST, PUT, PATCH, DELETE): ").upper()
        BODY = json.loads(input("Enter the body (JSON): ")) if input("Do you want to add a body (y/n): ") == "y" else None
        NOT_API_PATH = input("Is the path outside of /api (y/n): ") == "y"

        RESULT = nomad_sdk.misc_functions(URL_PATH, METHOD, BODY, NOT_API_PATH)

        print(json.dumps(RESULT, indent=4))
    except:
        raise Exception()
    
if __name__ == "__main__":
    while True:
        print("Do you want to clear the server cache, get the config, get the server time, call a misc function, or exit?")
        USER_INPUT = input("Enter clear, config, time, or misc: ")

        if USER_INPUT == "clear":
            clear_server_cache()
        elif USER_INPUT == "config":
            get_config()
        elif USER_INPUT == "time":
            get_server_time()
        elif USER_INPUT == "misc":
            misc_functions()
        elif USER_INPUT == "exit":
            break
        else:
            print("Invalid input")
