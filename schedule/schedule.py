from nomad_media_pip.src.nomad_sdk import Nomad_SDK
from config import config

nomad_sdk = Nomad_SDK(config)

import json

def get_input(prompt, required):
    return input(f"Enter {prompt}: ") if required or input(f"Do you want to add {prompt} (y/n): ") == "y" else None

def get_dict(prompt, keys, required):
    return {key: input(f"Enter {prompt} {key}: ") for key in keys} if required or input(f"Do you want to add {prompt} (y/n): ") == "y" else None

def get_list(prompt, keys, required):
    items = []
    if required or input(f"Do you want to add {prompt} (y/n): ") == "y":
        while True:
            items.append({key: input(f"Enter {prompt} {key}: ") for key in keys})
            if not required or input(f"Do you want to add another {prompt} (y/n): ") == "n":
                break
    return items

def get_bool(prompt):
    return True if input(f"{prompt} (y/n): ") == "y" else False

def get_properties(prompt, required):
    properties = {}
    if required or input(f"Do you want to add {prompt} (y/n): ") == "y":
        while True:
            key = input(f"Enter {prompt} key: ")
            properties[key] = input(f"Enter {prompt} value: ")
            if input(f"Do you want to add another {prompt} (y/n): ") == "n":
                break
    return properties if properties else None

def get_data(prompts):
    data = {}
    for key, value in prompts.items():
        type = value[1]
        if type == "input":
            prompt, type, required = value
            data[key] = get_input(prompt, required)
        elif type == "int":
            prompt, type, required = value
            entered = get_input(prompt, required)
            data[key] = int(entered) if entered else None
        elif type == "dict":
            prompt, type, keys, required = value
            data[key] = get_dict(prompt, keys, required)
        elif type == "list":
            prompt, type, keys, required = value
            data[key] = get_list(prompt, keys, required)
        elif type == "bool":
            prompt, type, required = value
            data[key] = get_bool(prompt)
        elif type == "properties":
            prompt, type, required = value
            data[key] = get_properties(prompt, required)
        else:
            data[key] = value

    return data

def get_days():
    SEARCH_INFO = nomad_sdk.search(None, None, None, 
        [
            {
                "fieldName": "contentDefinitionId",
                "operator": "Equals",
                "values": "fc8042c1-1ade-400d-b0aa-02937e658ae6",
            },
            {
                "fieldName": "languageId",
                "operator": "Equals",
                "values": "c66131cd-27fc-4f83-9b89-b57575ac0ed8"
            }
        ], None, None, None, None, True, None)

    return SEARCH_INFO["items"]

DAYS = get_days()

def get_day_lookups(day_names):
    names = [name.strip() for name in day_names.split(",")]
    return [{"id": day["id"], "description": day["title"]} for day in DAYS if day["title"] in names]

def create_intelligent_playlist():
    try:
        prompts = {
            "collections": ("collection", "list", ["id", "description"], False),
            "end_search_date": ("end search date (YYYY-MM-DD)", "input", False),
            "end_search_duration_in_minutes": ("end search duration (in minutes)", "int", True),
            "name": ("name", "input", True),
            "related_contents": ("related content", "list", ["id", "description"], False),
            "search_date": ("search date (YYYY-MM-DD)", "input", False),
            "search_duration_in_minutes": ("search duration (in minutes)", "int", True),
            "search_filter_type": ("search filter type (Random, RandomWithinDateRange, Newest, or NewestNotPlayed)", "input", True),
            "tags": ("tag", "list", ["id", "description"], False),
            "thumbnail_asset": ("thumbnail asset", "dict", ["id", "description"], False),
        }

        data = get_data(prompts)

        INFO = nomad_sdk.create_intelligent_playlist(**data)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def create_intelligent_schedule():
    try:
        prompts = {
            "default_video_asset": ("default video asset", "dict", ["id", "description"], True),
            "name": ("name", "input", True),
            "thumbnail_asset": ("thumbnail asset", "dict", ["id", "description"], False),
            "time_zone_id": ("time zone id", "input", False),
            "route_name": ("route name", "input", False),
            "loop_playlist": ("loop playlist", "bool", False),
            "properties": ("property", "properties", False),
        }

        data = get_data(prompts)

        INFO = nomad_sdk.create_intelligent_schedule(**data)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def create_playlist():
    try:
        prompts = {
            "name": ("name", "input", True),
            "thumbnail_asset": ("thumbnail asset", "dict", ["id",], False),
            "loop_playlist": ("loop playlist", "bool", False),
            "default_video_asset": ("default video asset", "dict", ["id"], False),
            "route_name": ("route name", "input", False),
            "time_zone_id": ("time zone id", "input", False),
            "properties": ("property", "properties", False),
        }

        data = get_data(prompts)

        INFO = nomad_sdk.create_playlist(**data)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()

def create_playlist_video():
    try:
        prompts = {
            "playlist_id": ("playlist id", "input", True),
            "video_asset": ("asset", "dict", ["id"], True),
            "previous_item": ("previous item id", "input", False)
        }

        data = get_data(prompts)

        INFO = nomad_sdk.create_playlist_video(**data)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def create_schedule_item_asset():
    try:
        prompts = {
            "schedule_id": ("schedule id", "input", True),
            "asset": ("asset", "dict", ["id"], True),
            "days": ("days (day names separated by comma)", "input", True),
            "duration_time_code": ("duration time code (hh:mm:ss;fr)", "input", True),
            "end_time_code": ("end time code (hh:mm:ss;fr)", "input", True),
            "previous_item": ("previous item id", "input", False),
            "time_code": ("time code (hh:mm:ss;fr)", "input", True),
        }

        data = get_data(prompts)
        data["days"] = get_day_lookups(data["days"])

        INFO = nomad_sdk.create_schedule_item_asset(**data)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()

def create_schedule_item_live_channel():
    try:
        prompts = {
            "schedule_id": ("schedule id", "input", True),
            "days": ("days (day names separated by comma)", "input", True),
            "duration_time_code": ("duration time code (hh:mm:ss;fr)", "input", True),
            "end_time_code": ("end time code (hh:mm:ss;fr)", "input", True),
            "live_channel": ("live channel", "dict", ["id"], True),
            "previous_item": ("previous item id", "input", False),
            "time_code": ("time code (hh:mm:ss;fr)", "input", True),
        }

        data = get_data(prompts)

        data["days"] = get_day_lookups(data["days"])

        INFO = nomad_sdk.create_schedule_item_live_channel(**data)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def create_schedule_item_playlist_schedule():
    try:
        prompts = {
            "schedule_id": ("schedule id", "input", True),
            "days": ("days (day names separated by comma)", "input", True),
            "duration_time_code": ("duration time code (hh:mm:ss;fr)", "input", True),
            "end_time_code": ("end time code (hh:mm:ss;fr)", "input", True),
            "playlist_schedule": ("playlistSchedule", "dict", ["id"], True),
            "previous_item": ("previous item id", "input", False),
            "time_code": ("time code (hh:mm:ss;fr)", "input", True),
        }

        data = get_data(prompts)

        data["days"] = get_day_lookups(data["days"])

        INFO = nomad_sdk.create_schedule_item_playlist_schedule(**data)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
            
def create_schedule_item_search_filter():
    try:
        prompts = {
            "schedule_id": ("schedule id", "input", True),\
            "collections": ("collection", "list", ["id", "description"], False),
            "days": ("days (day names separated by comma)", "input", True),
            "duration_time_code": ("duration time code (hh:mm:ss;fr)", "input", True),
            "end_search_date": ("end search date (YYYY-MM-DD)", "input", False),
            "end_search_duration_in_minutes": ("end search duration (in minutes)", "int", True),
            "end_time_code": ("end time code (hh:mm:ss;fr)", "input", True),
            "previous_item": ("previous item id", "input", False),
            "related_contents": ("related content", "list", ["id", "description"], False),
            "search_date": ("search date (YYYY-MM-DD)", "input", False),
            "search_duration_in_minutes": ("search duration (in minutes)", "int", True),
            "search_filter_type": ("search filter type (Random, RandomWithinDateRange, Newest, or NewestNotPlayed)", "input", True),
            "tags": ("tag", "list", ["id", "description"], False),
            "time_code": ("time code (hh:mm:ss;fr)", "input", True),
        }

        data = get_data(prompts)

        data["days"] = get_day_lookups(data["days"])

        INFO = nomad_sdk.create_schedule_item_search_filter(**data)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def delte_intelligent_playlist():
    try:
        ID = input("Enter intelligent playlist id: ")

        nomad_sdk.delete_intelligent_playlist(ID)
    except:
        raise Exception()
    
def delete_intelligent_schedule():
    try:
        ID = input("Enter intelligent schedule id: ")

        nomad_sdk.delete_intelligent_schedule(ID)
    except:
        raise Exception()
    
def delete_playlist():
    try:
        ID = input("Enter playlist id: ")

        nomad_sdk.delete_playlist(ID)
    except:
        raise Exception()
    
def delete_schedule_item():
    try:
        SCHEDULE_ID = input("Enter schedule id: ")
        ITEM_ID = input("Enter item id: ")

        nomad_sdk.delete_schedule_item(SCHEDULE_ID, ITEM_ID)
    except:
        raise Exception()
    
def get_intelligent_playlist():
    try:
        ID = input("Enter intelligent playlist id: ")

        INFO = nomad_sdk.get_intelligent_playlist(ID)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def get_intelligent_schedule():
    try:
        ID = input("Enter intelligent schedule: ")

        INFO = nomad_sdk.get_intelligent_schedule(ID)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def get_playlist():
    try:
        ID = input("Enter playlist id: ")

        INFO = nomad_sdk.get_playlist(ID)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def get_schedule_item():
    try:
        SCHEDULE_ID = input("Enter scheudle id: ")
        ITEM_ID = input("Enter item id: ")

        INFO = nomad_sdk.get_schedule_item(SCHEDULE_ID, ITEM_ID)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def get_schedule_items():
    try:
        SCHEDULE_ID = input("Enter scheudle id: ")

        INFO = nomad_sdk.get_schedule_items(SCHEDULE_ID)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def get_schedule_preview():
    try:
        SCHEDULE_ID = input("Enter scheudle id: ")

        INFO = nomad_sdk.get_schedule_preview(SCHEDULE_ID)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def move_schedule_item():
    try:
        SCHEDULE_ID = input("Enter scheudle id: ")
        ITEM_ID = input("Enter item id: ")
        PREVIOUS_ITEM_ID = input("Enter previous item id: ")

        nomad_sdk.move_schedule_item(SCHEDULE_ID, ITEM_ID, PREVIOUS_ITEM_ID)
    except:
        raise Exception()
    
def publish_intelligent_schedule():
    try:
        ID = input("Enter intelligent schedule: ")
        NUM_LOCKED_DAYS = int(input("Enter number of days you want the intelligent schedule to be locked: "))
        BACKGROUND = input("Enter if you want to publish in the background (y/n): ") == "y"

        nomad_sdk.publish_intelligent_schedule(ID, NUM_LOCKED_DAYS, BACKGROUND)
    except:
        raise Exception()
    
def start_schedule():
    try:
        ID = input("Enter schedule id: ")
        SKIP_CLEANUP_ON_FAILURE = input("Enter if you want to skip cleanup on failure (y/n): ") == "y"
        BACKGROUND = input("Enter if you want to start the schedule in the background (y/n): ") == "y"

        nomad_sdk.start_schedule(ID, SKIP_CLEANUP_ON_FAILURE, BACKGROUND)
    except:
        raise Exception()
    
def stop_schedule():
    try:
        ID = input("Enter schedule id: ")
        FORCE_STOP = input("Enter if you want to force stop (y/n): ") == "y"
        BACKGROUND = input("Enter if you want to stop the schedule in the background (y/n): ") == "y"

        nomad_sdk.stop_schedule(ID, FORCE_STOP, BACKGROUND)
    except:
        raise Exception()
    
def update_intelligent_playlist():
    try:
        prompts = {
            "schedule_id": ("id", "input", True),
            "collections": ("collection", "list", ["id", "description"], False),
            "end_search_date": ("end search date (YYYY-MM-DD)", "input", False),
            "end_search_duration_in_minutes": ("end search duration (in minutes)", "int", False),
            "name": ("name", "input", False),
            "related_contents": ("related content", "list", ["id", "description"], False),
            "search_date": ("search date (YYYY-MM-DD)", "input", False),
            "search_duration_in_minutes": ("search duration (in minutes)", "int", False),
            "search_filter_type": ("search filter type (Random, RandomWithinDateRange, Newest, or NewestNotPlayed)", "input", False),
            "tags": ("tag", "list", ["id", "description"], False),
            "thumbnail_asset": ("thumbnail asset", "dict", ["id", "description"], False),
        }

        data = get_data(prompts)

        INFO = nomad_sdk.update_intelligent_playlist(**data)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def update_intelligent_schedule():
    try:
        prompts = {
            "schedule_id": ("id", "input", True),
            "default_video_asset": ("default video asset", "dict", ["id", "description"], False),
            "name": ("name", "input", False),
            "thumbnail_asset": ("thumbnail asset", "dict", ["id", "description"], False),
            "time_zone_id": ("time zone id", "input", False),
        }

        data = get_data(prompts)

        INFO = nomad_sdk.update_intelligent_schedule(**data)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def update_playlist():
    try:
        prompts = {
            "schedule_id": ("id", "input", True),
            "name": ("name", "input", False),
            "thumbnail_asset": ("thumbnail asset", "dict", ["id", "description"], False),
            "loop_playlist": ("loop playlist", "bool", False),
            "default_video_asset": ("default video asset", "dict", ["id", "description"], False),
            "route_name": ("route name", "input", False),
            "time_zone_id": ("time zone id", "input", False),
            "properties": ("property", "properties", False),
        }

        data = get_data(prompts)

        INFO = nomad_sdk.update_playlist(**data)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def update_playlist_video():
    try:
        prompts = {
            "playlist_id": ("playlist id", "input", True),
            "item_id": ("item id", "input", True),
            "asset": ("asset", "dict", ["id", "description"], False)
        }

        data = get_data(prompts)

        INFO = nomad_sdk.update_playlist_video(**data)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def update_schedule_item_asset():
    try:
        prompts = {
            "schedule_id": ("schedule id", "input", True),
            "item_id": ("item id", "input", True),
            "asset": ("asset", "dict", ["id", "description"], False),
            "days": ("days (day names separated by comma)", "input", False),
            "duration_time_code": ("duration time code (hh:mm:ss;fr)", "input", False),
            "end_time_code": ("end time code (hh:mm:ss;fr)", "input", False),
            "time_code": ("time code (hh:mm:ss;fr)", "input", False),
        }

        data = get_data(prompts)

        if data["days"]:   
            data["days"] = get_day_lookups(data["days"])

        INFO = nomad_sdk.update_schedule_item_asset(**data)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def update_schedule_item_live_channel():
    try:
        prompts = {
            "schedule_id": ("schedule id", "input", True),
            "item_id": ("item id", "input", True),
            "days": ("days (day names separated by comma)", "input", False),
            "duration_time_code": ("duration time code (hh:mm:ss;fr)", "input", False),
            "end_time_code": ("end time code (hh:mm:ss;fr)", "input", False),
            "live_channel": ("live channel", "dict", ["id", "description"], False),
            "time_code": ("time code (hh:mm:ss;fr)", "input", False),
        }

        data = get_data(prompts)

        if data["days"]:
            data["days"] = get_day_lookups(data["days"])

        INFO = nomad_sdk.update_schedule_item_live_channel(**data)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def update_schedule_item_playlist():
    try:
        prompts = {
            "schedule_id": ("schedule id", "input", True),
            "item_id": ("item id", "input", True),
            "days": ("days (day names separated by comma)", "input", False),
            "duration_time_code": ("duration time code (hh:mm:ss;fr)", "input", False),
            "end_time_code": ("end time code (hh:mm:ss;fr)", "input", False),
            "playlist_schedule": ("playlistSchedule", "dict", ["id", "description"], False),
            "time_code": ("time code (hh:mm:ss;fr)", "input", False),
        }

        data = get_data(prompts)

        if data["days"]:
            data["days"] = get_day_lookups(data["days"])

        INFO = nomad_sdk.update_schedule_item_playlist_schedule(**data)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
def update_schedule_item_search_filter():
    try:
        prompts = {
            "schedule_id": ("schedule id", "input", True),
            "item_id": ("item id", "input", True),
            "collections": ("collection", "list", ["id", "description"], False),
            "days": ("days (day names separated by comma)", "input", False),
            "duration_time_code": ("duration time code (hh:mm:ss;fr)", "input", False),
            "end_search_date": ("end search date (YYYY-MM-DD)", "input", False),
            "end_search_duration_in_minutes": ("end search duration (in minutes)", "int", False),
            "end_time_code": ("end time code (hh:mm:ss;fr)", "input", False),
            "related_contents": ("related content", "list", ["id", "description"], False),
            "search_date": ("search date (YYYY-MM-DD)", "input", False),
            "search_duration_in_minutes": ("search duration (in minutes)", "int", False),
            "search_filter_type": ("search filter type (Random, RandomWithinDateRange, Newest, or NewestNotPlayed)", "input", False),
            "tags": ("tag", "list", ["id", "description"], False),
            "time_code": ("time code (hh:mm:ss;fr)", "input", False),
            "previous_item": ("previous item id", "input", False),
        }

        data = get_data(prompts)

        if data["days"]:
            data["days"] = get_day_lookups(data["days"])

        INFO = nomad_sdk.update_schedule_item_search_filter(**data)
        print(json.dumps(INFO, indent=4))
    except:
        raise Exception()
    
functions = {
    "1": create_intelligent_playlist,
    "2": create_intelligent_schedule,
    "3": create_playlist,
    "4": create_playlist_video,
    "5": create_schedule_item_asset,
    "6": create_schedule_item_live_channel,
    "7": create_schedule_item_playlist_schedule,
    "8": create_schedule_item_search_filter,
    "9": delte_intelligent_playlist,
    "10": delete_intelligent_schedule,
    "11": delete_playlist,
    "12": delete_schedule_item,
    "13": get_intelligent_playlist,
    "14": get_intelligent_schedule,
    "15": get_playlist,
    "16": get_schedule_item,
    "17": get_schedule_items,
    "18": get_schedule_preview,
    "19": move_schedule_item,
    "20": publish_intelligent_schedule,
    "21": start_schedule,
    "22": stop_schedule,
    "23": update_intelligent_playlist,
    "24": update_intelligent_schedule,
    "25": update_playlist,
    "26": update_schedule_item_asset,
    "27": update_schedule_item_live_channel,
    "28": update_schedule_item_playlist,
    "29": update_schedule_item_search_filter,
    "30": update_playlist_video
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