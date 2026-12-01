from nomad_media_pip.src.nomad_sdk import Nomad_SDK
from config import config

nomad_sdk = Nomad_SDK(config)

import json

def check_channel_names(name):
    CHANNELS = nomad_sdk.get_live_channels()

    return not any(channel["name"] == name for channel in CHANNELS or [])

def check_input_names(name):
    INPUTS = nomad_sdk.get_live_inputs()

    return not any(input["name"] == name for input in INPUTS or [])

def get_channels_main():
    try:
        CHANNELS_RESPONSE = nomad_sdk.get_live_channels()

        print(json.dumps(CHANNELS_RESPONSE, indent=4))

    except:
        raise Exception("Getting live channels failed")
    
def get_channel_main():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to get: ")

        CHANNEL_RESPONSE = nomad_sdk.get_live_channel(CHANNEL_ID)

        print(json.dumps(CHANNEL_RESPONSE, indent=4))

    except:
        raise Exception("Getting live channel failed")
    
def inputs_main():
    try:

        INPUTS_RESPONSE = nomad_sdk.get_live_inputs()

        print(json.dumps(INPUTS_RESPONSE, indent=4))

    except:
        raise Exception("Getting live inputs failed")
    
def input_main():
    try:
        INPUT_ID = input("Enter the input id of the input you want to get: ")

        INPUT_RESPONSE = nomad_sdk.get_live_input(INPUT_ID)

        print(json.dumps(INPUT_RESPONSE, indent=4))

    except:
        raise Exception("Getting live input failed")

def live_channel_refresh_main():
    try:
        nomad_sdk.live_channel_refresh()

    except:
        raise Exception("Refreshing live channels failed")

def create_live_channel_main():
    try:
        while True:
            #test
            NAME = input("Enter Live Channel Name: ")

            UNIQUE = check_channel_names(NAME)

            if UNIQUE:
                break

            print(f"Channel Name {NAME} is already taken")

        THUMBNAIL_IMAGE = input("Enter the thumbnail image id: ") if input("Do you want to add a thumbnail image (y/n)?: ") == "y" else None
        FOLDER_ID = input("Enter the id of the folder you want to archive to: ") if input("Do you want to archive to a folder (y/n)?: ") == "y" else None

        ENABLE_HIGH_AVAILABLIITY = input("Do you want to enable high availability (y/n)?: ") == "y"
        ENABLE_LIVE_CLIPPING = input("Do you want to enable live clipping (y/n)?: ") == "y"
        IS_SECURE_OUTPUT = input("Do you want to enable secure output (y/n)?: ") == "y"
        OUTPUT_SCREENSHOTS = input("Do you want to enable output screenshots (y/n)?: ") == "y"

        TYPE = input("Enter the type of channel you want to create (External, IVS, Normal, Realtime): ")

        if TYPE == "External":
            URL = input("Enter the URL of the channel: ")
        else:
            URL = None

        SECURITY_GROUPS = [SECURITY_GROUP.strip() for SECURITY_GROUP in input("Enter the security groups of the channel (Content Manager, Everyone, Guest) (separated by comma): ").split(",")] if input("Do you want to add security groups (y/n)?: ") == "y" else None
        EXTERNAL_OUTPUT_PROFILE_IDS = input("Enter the external output profile ids of the channel (separated by comma): ").split(",") if input("Do you want to add external output profiles (y/n)?: ") == "y" else None
        EXTERNAL_OUTPUT_PROFILES = [{"id": PROFILE_ID.strip()} for PROFILE_ID in EXTERNAL_OUTPUT_PROFILE_IDS] if EXTERNAL_OUTPUT_PROFILE_IDS else None

        print(f"Creating Live Channel [{NAME}]...")

        CHANNEL_RESPONSE = nomad_sdk.create_live_channel(NAME, THUMBNAIL_IMAGE, FOLDER_ID, 
                                               ENABLE_HIGH_AVAILABLIITY, ENABLE_LIVE_CLIPPING,
                                               IS_SECURE_OUTPUT, OUTPUT_SCREENSHOTS, TYPE, URL,
                                               SECURITY_GROUPS, EXTERNAL_OUTPUT_PROFILES)
        
        if CHANNEL_RESPONSE == None or not "id" in CHANNEL_RESPONSE:
            print("Creating Channel failed")
            raise Exception()

        print(json.dumps(CHANNEL_RESPONSE, indent=4))

    except:
        raise Exception("Creating live channel failed")

def clip_live_channel_main():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to clip: ")
        START_TIME = input("Enter the start time code of the clip (hh:mm:ss;ff): ")
        END_TIME = input("Enter the end time of the clip (hh:mm:ss): ") if input("Do you want to set a end time (y/n)?: ") == "y" else None
        NAME = input("Enter the name of the clip: ") if input("Do you want to set a name (y/n)?: ") == "y" else None
        OUTPUT_FOLDER_ID = input("Enter the id of the folder you want to archive to: ")
        TAGS_IDS = [{"id": TAG_ID.strip()} for TAG_ID in input("Enter the tags ids of the tags (separated by comma): ").split(",")] if input("Do you want to add tags (y/n)?: ") == "y" else None
        COLLECTION_IDS = [{"id": COLLECTION_ID.strip()} for COLLECTION_ID in input("Enter the collection ids of the collections (separated by comma): ").split(",")] if input("Do you want to add collections (y/n)?: ") == "y" else None
        RELATED_CONTENT_IDS = [{"id": RELATED_CONTENT_ID.strip()} for RELATED_CONTENT_ID in input("Enter the related content ids of the related content (separated by comma): ").split(",")] if input("Do you want to add related content (y/n)?: ") == "y" else None
        VIDEO_BITRATE = int(input("Enter the video bitrate of the clip: ")) if input("Do you want to set a video bitrate (y/n)?: ") == "y" else None
        AUDIO_TRACKS = [{"id": AUDIO_TRACK_ID.strip()} for AUDIO_TRACK_ID in input("Enter the audio track ids of the clip (separated by comma): ").split(",")] if input("Do you want to set audio tracks (y/n)?: ") == "y" else None
        USE_HLS_SEGMENT_BASED_CLIPPING = input("Do you want to use HLS segment based clipping (y/n)?: ") == "y"

        CLIP_RESPONSE = nomad_sdk.clip_live_channel(CHANNEL_ID, START_TIME, END_TIME, NAME, 
                                                    OUTPUT_FOLDER_ID, TAGS_IDS, COLLECTION_IDS,
                                                    RELATED_CONTENT_IDS, VIDEO_BITRATE, 
                                                    AUDIO_TRACKS, USE_HLS_SEGMENT_BASED_CLIPPING)

        print(json.dumps(CLIP_RESPONSE, indent=4))

    except:
        raise Exception("Clipping live channel failed")
    
def get_next_event_main():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to get the next event from: ")

        NEXT_EVENT_RESPONSE = nomad_sdk.next_event(CHANNEL_ID)

        print(json.dumps(NEXT_EVENT_RESPONSE, indent=4))

    except:
        raise Exception("Getting next event failed")
    
def start_output_tracking_main():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to start output tracking: ")

        OUTPUT_TRACKING_RESPONSE = nomad_sdk.start_output_tracking(CHANNEL_ID)

        print(json.dumps(OUTPUT_TRACKING_RESPONSE, indent=4))

    except:
        raise Exception("Starting output tracking failed")

def record_live_channel_from_hls_artifacts_main():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to record: ")
        RECORDING_BASE_FILE_NAME = input("Enter the base file name of the recording (without extension): ")
        FOLDER_ID = input("Enter the id of the folder you want to save the recording to: ")
        RECORDING_START_DATE_TIME = input("Enter the start date time of the recording in UTC (YYYY-MM-DDTHH:MM:SSZ): ")
        RECORDING_DURATION_SECONDS = float(input("Enter the duration of the recording in seconds: "))
        RUN_IN_BACKGROUND = input("Do you want to run the recording in the background (y/n)?: ") == "y"

        RECORDING_RESPONSE = nomad_sdk.record_live_channel_from_hls_artifacts(CHANNEL_ID, RECORDING_BASE_FILE_NAME,
                                                                              FOLDER_ID, RECORDING_START_DATE_TIME,
                                                                              RECORDING_DURATION_SECONDS, RUN_IN_BACKGROUND)

        print(json.dumps(RECORDING_RESPONSE, indent=4))

    except:
        raise Exception("Recording live channel from HLS artifacts failed")

def get_live_channel_participant_token_main():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to get a participant token for: ")

        PARTICIPANT_TOKEN_RESPONSE = nomad_sdk.get_live_channel_participant_token(CHANNEL_ID)

        print(json.dumps(PARTICIPANT_TOKEN_RESPONSE, indent=4))

    except:
        raise Exception("Getting live channel participant token failed")

def update_live_channel_main():
    try:
        ID = input("Enter the channel id of the channel you want to update: ")

        while True:
            NAME = input("Enter Live Channel Name: ")

            UNIQUE = check_channel_names(NAME)

            if UNIQUE:
                break

            print(f"Channel Name {NAME} is already taken")

        THUMBNAIL_IMAGE = input("Enter the thumbnail image id: ")
        FOLDER_ID = input("Enter the id of the folder you want to archive to: ")

        ENABLE_HIGH_AVAILABLIITY = input("Do you want to enable high availability (y/n)?: ") == "y"
        ENABLE_LIVE_CLIPPING = input("Do you want to enable live clipping (y/n)?: ") == "y"
        IS_SECURE_OUTPUT = input("Do you want to enable secure output (y/n)?: ") == "y"
        OUTPUT_SCREENSHOTS = input("Do you want to enable output screenshots (y/n)?: ") == "y"

        TYPE = input("Enter the type of channel you want to create (External, IVS, Normal, Realtime): ")

        if TYPE == "External":
            URL = input("Enter the URL of the channel: ")
        else:
            URL = None

        SECURITY_GROUPS = [SECURITY_GROUP.strip() for SECURITY_GROUP in input("Enter the security groups of the channel (Content Manager, Everyone, Guest) (separated by comma): ").split(",")] if input("Do you want to add security groups (y/n)?: ") == "y" else None
        EXTERNAL_OUTPUT_PROFILE_IDS = input("Enter the external output profile ids of the channel (separated by comma): ").split(",") if input("Do you want to add external output profiles (y/n)?: ") == "y" else None
        EXTERNAL_OUTPUT_PROFILES = [{"id": PROFILE_ID.strip()} for PROFILE_ID in EXTERNAL_OUTPUT_PROFILE_IDS] if EXTERNAL_OUTPUT_PROFILE_IDS else None

        print(f"Updating Live Channel [{NAME}]...")

        CHANNEL_RESPONSE = nomad_sdk.update_live_channel(ID, NAME, THUMBNAIL_IMAGE, FOLDER_ID, 
                                               ENABLE_HIGH_AVAILABLIITY, ENABLE_LIVE_CLIPPING,
                                               IS_SECURE_OUTPUT, OUTPUT_SCREENSHOTS, TYPE, URL,
                                               SECURITY_GROUPS, EXTERNAL_OUTPUT_PROFILES)

        if CHANNEL_RESPONSE == None or not "id" in CHANNEL_RESPONSE:
            print("Updating Channel failed")
            raise Exception()

        return CHANNEL_RESPONSE

    except:
        raise Exception("Updating live channel failed")
def add_asset_schedule_event_to_channel():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to add an asset to: ")
        ASSET_ID = input("Enter the asset id of the asset you want to add to the channel: ")
        IS_LOOP = input("Do you want to loop the input (y/n)?: ") == "y"
        DURATION_TIME_CODE = input("Enter the duration of the asset you want to add to the channel (hh:mm:ss): ") if input("Do you want to set a duration (y/n)?: ") == "y" else None
        PREVIOUS_ID = input("Enter the schedule event id of the previous asset you want to add to the channel: ") if input("Do you want to set a previous asset (y/n)?: ") == "y" else None


        ADD_ASSET_SCHEDULE_EVENT_RESPONSE = nomad_sdk.add_asset_schedule_event(CHANNEL_ID, {"id": ASSET_ID}, IS_LOOP,
                                                                               DURATION_TIME_CODE, PREVIOUS_ID)
        print(json.dumps(ADD_ASSET_SCHEDULE_EVENT_RESPONSE, indent=4))

    except:
        raise Exception("Adding asset schedule event to channel failed")

def get_asset_schedule_event():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to get an asset from: ")
        SCHEDULE_EVENT_ID = input("Enter the schedule event id of the asset you want to get from the channel: ")

        SCHEDULE_EVENT_RESPONSE = nomad_sdk.get_asset_schedule_event(CHANNEL_ID, SCHEDULE_EVENT_ID)

        print(json.dumps(SCHEDULE_EVENT_RESPONSE, indent=4))
    except:
        raise Exception("Getting asset schedule event failed")
    
def update_asset_schedule_event():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to update an asset from: ")
        SCHEDULE_EVENT_ID = input("Enter the schedule event id of the asset you want to update from the channel: ")

        ASSET_ID = input("Enter the asset id of the asset you want to update from the channel: ") if input("Do you want to update the asset id (y/n)?: ") == "y" else None
        IS_LOOP = input("Do you want to loop the input (y/n)?: ") == "y"
        DURATION_TIME_CODE = input("Enter the duration of the asset you want to update from the channel (hh:mm:ss): ") if input("Do you want to set a duration (y/n)?: ") == "y" else None

        if ASSET_ID:
            ASSET = {"id": ASSET_ID}
        else:
            ASSET = None

        UPDATE_ASSET_SCHEDULE_EVENT_RESPONSE = nomad_sdk.update_asset_schedule_event(SCHEDULE_EVENT_ID, CHANNEL_ID,
                                                                                     ASSET, IS_LOOP,
                                                                                     DURATION_TIME_CODE)
        print(json.dumps(UPDATE_ASSET_SCHEDULE_EVENT_RESPONSE, indent=4))

    except:
        raise Exception("Updating asset schedule event from channel failed")

def remove_asset_schedule_event_from_channel():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to remove an asset from: ")
        SCHEDULE_EVENT_ID = input("Enter the schedule event id of the asset you want to remove from the channel: ")

        nomad_sdk.remove_asset_schedule_event(CHANNEL_ID, SCHEDULE_EVENT_ID)

    except:
        raise Exception("Removing asset schedule event from channel failed")
    
def move_asset_schedule_event_in_channel():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to move an asset from: ")
        SCHEDULE_EVENT_ID = input("Enter the schedule event id of the asset you want to move from the channel: ")
        PREVIOUS_ID = input("Enter the schedule event id of the previous asset you want to move from the channel: ")

        MOVE_ASSET_SCHEDULE_EVENT = nomad_sdk.move_schedule_event(CHANNEL_ID, SCHEDULE_EVENT_ID, PREVIOUS_ID)

        print(json.dumps(MOVE_ASSET_SCHEDULE_EVENT, indent=4))

    except:
        raise Exception("Moving asset schedule event in channel failed")
    
def create_live_input_main():
    try:
        while True:
            NAME = input("Enter Live Input Name: ")

            UNIQUE = check_input_names(NAME)

            if UNIQUE:
                break

            print(f"Input Name {NAME} is already taken")

        while True:
            TYPE = input("Enter the type of input you want to create (RTMP_PULL, RTMP_PUSH, RTP_PUSH, UDP_PUSH, URL_PULL): ")

            if TYPE == "RTMP_PULL" or TYPE == "RTP_PUSH" or TYPE == "URL_PULL":
                print("Must start with http or rtmp")
                SOURCE = input("Enter Source: ")
                break
            elif TYPE == "RTMP_PUSH":
                print("Please use the following format: ###.###.###.###/##")
                SOURCE = input("Enter Source Video IP/CIDR Address: ")
                break
            elif TYPE == "UDP_PUSH":
                SOURCE = None
                break
            else:
                print("Invalid input")

        IS_STANDARD = input("Do you want to enable standard mode (y/n)?: ") == "y"
        VIDEO_ASSET_ID = input("Enter the asset id of the video asset you want to add to the input: ") if input("Do you want to add a video asset (y/n)?: ") == "y" else None
        DESTINATIONS = json.loads(input("Enter the destinations of the input as a JSON array of {ip, port, url} objects: ")) if input("Do you want to add destinations (y/n)?: ") == "y" else None
        SOURCES = json.loads(input("Enter the sources of the input as a JSON array of {ip, port, url} objects: ")) if input("Do you want to add sources (y/n)?: ") == "y" else None


        INPUT_RESPONSE = nomad_sdk.create_live_input(NAME, SOURCE, TYPE, IS_STANDARD, VIDEO_ASSET_ID,
                                                     DESTINATIONS, SOURCES)

        if INPUT_RESPONSE == None or not "id" in INPUT_RESPONSE:
            raise Exception()

        print(json.dumps(INPUT_RESPONSE, indent=4))

    except:
        raise Exception("Creating live input failed")
        

def update_live_input_main():
    try:
        ID = input("Enter the input id of the input you want to update: ")

        while True:
            NAME = input("Enter Live Input Name: ")

            INPUTS = nomad_sdk.get_live_inputs()

            UNIQUE = check_input_names(NAME)

            if UNIQUE:
                break

            print(f"Input Name {NAME} is already taken")

        while True:
            TYPE = input("Enter the type of input you want to create (RTMP_PULL, RTMP_PUSH, RTP_PUSH, UDP_PUSH, URL_PULL): ")

            if TYPE == "RTMP_PULL" or TYPE == "RTP_PUSH" or TYPE == "URL_PULL":
                print("Must start with http or rtmp")
                SOURCE = input("Enter Source: ")
                break
            elif TYPE == "RTMP_PUSH":
                print("Please use the following format: ###.###.###.###/##")
                SOURCE = input("Enter Source Video IP/CIDR Address: ")
                break
            elif TYPE == "UDP_PUSH":
                SOURCE = None
                break
            else:
                print("Invalid input")

        IS_STANDARD = input("Do you want to enable standard mode (y/n)?: ") == "y"
        VIDEO_ASSET_ID = input("Enter the asset id of the video asset you want to add to the input: ") if input("Do you want to add a video asset (y/n)?: ") == "y" else None
        DESTINATIONS = json.loads(input("Enter the destinations of the input as a JSON array of {ip, port, url} objects: ")) if input("Do you want to add destinations (y/n)?: ") == "y" else None
        SOURCES = json.loads(input("Enter the sources of the input as a JSON array of {ip, port, url} objects: ")) if input("Do you want to add sources (y/n)?: ") == "y" else None

        INPUT_RESPONSE = nomad_sdk.update_live_input(ID, NAME, SOURCE, TYPE, IS_STANDARD, VIDEO_ASSET_ID,
                                                     DESTINATIONS, SOURCES)

        if INPUT_RESPONSE == None or not "id" in INPUT_RESPONSE:
            raise Exception()
        
        print(json.dumps(INPUT_RESPONSE, indent=4))

    except:
        raise Exception("Updating live input failed")


def add_live_input_to_live_channel():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to add an input to: ")
        LIVE_INPUT = {
            "id": input("Enter the input id of the input you want to add to the channel: "),
            "description": input("Enter the name of the input you want to add to the channel: ")
        }

        BACKUP_LIVE_INPUT = None
        if input("Do you want to add a backup input (y/n)?: ") == "y":
            BACKUP_INPUT_ID = input("Enter the input id of the backup input you want to add to the channel: ")
            BACKUP_INPUT_NAME = input("Enter the name of the backup input you want to add to the channel: ")
            BACKUP_LIVE_INPUT = {"id": BACKUP_INPUT_ID, "description": BACKUP_INPUT_NAME}


        if input("Do you want to have a fixed on air time (y/n)?: ") == "y":
            ON_AIR_TIME = input("Enter the on air time of the input you want to add to the channel in UTC (YYYY-MM-DDTHH:MM:SSZ): ")
        else:
            ON_AIR_TIME = None

        PREVIOUS_ID = input("Enter the schedule event id of the previous input you want to add to the channel: ") if input("Do you want to set a previous input (y/n)?: ") == "y" else None


        ADD_INPUT_SCHEDULE_EVENT_RESPONSE = nomad_sdk.add_input_schedule_event(CHANNEL_ID, LIVE_INPUT, BACKUP_LIVE_INPUT,
                                                                               ON_AIR_TIME, PREVIOUS_ID)
        if (ADD_INPUT_SCHEDULE_EVENT_RESPONSE == None):
            raise Exception()
        
        print(json.dumps(ADD_INPUT_SCHEDULE_EVENT_RESPONSE, indent=4))
        
    except:
        raise Exception("Adding Live Input to the Live Channel failed")

def get_live_input_schedule_event():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to get an input from: ")
        INPUT_ID = input("Enter the request id of the input you want to get from the channel: ")

        INPUT_RESPONSE = nomad_sdk.get_input_schedule_event(CHANNEL_ID, INPUT_ID)

        print(json.dumps(INPUT_RESPONSE, indent=4))
    except:
        raise Exception("Getting live input schedule event failed")
    
def update_live_input_schedule_event():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to update an input from: ")
        EVENT_ID = input("Enter the event id of the input you want to update from the channel: ")

        LIVE_INPUT_ID = input("Enter the input id of the input you want to update from the channel: ") if input("Do you want to update the input id (y/n)?: ") == "y" else None
        LIVE_INPUT = {"id": LIVE_INPUT_ID} if LIVE_INPUT_ID else None

        BACKUP_LIVE_INPUT_ID = input("Enter the input id of the backup input you want to update from the channel: ") if input("Do you want to update the backup input id (y/n)?: ") == "y" else None
        BACKUP_LIVE_INPUT = {"id": BACKUP_LIVE_INPUT_ID} if BACKUP_LIVE_INPUT_ID else None

        if input("Do you want to have a fixed on air time (y/n)?: ") == "y":
            ON_AIR_TIME = input("Enter the on air time of the input you want to update from the channel in UTC (YYYY-MM-DDTHH:MM:SSZ): ")
        else:
            ON_AIR_TIME = None

        UPDATE_INPUT_SCHEDULE_EVENT_RESPONSE = nomad_sdk.update_input_schedule_event(EVENT_ID, CHANNEL_ID,
                                                                                     LIVE_INPUT, BACKUP_LIVE_INPUT,
                                                                                     ON_AIR_TIME)
        print(json.dumps(UPDATE_INPUT_SCHEDULE_EVENT_RESPONSE, indent=4))

    except:
        raise Exception("Updating live input schedule event from channel failed")

def remove_live_input_from_live_channel():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to remove an input from: ")
        INPUT_ID = input("Enter the request id of the input you want to remove from the channel: ")

        nomad_sdk.remove_input_schedule_event(CHANNEL_ID, INPUT_ID)

    except:
        raise Exception("Removing Live Input from the Live Channel failed")

def start_live_channel_main():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to start: ")    
        WAIT_FOR_START = input("Do you want to wait for the channel to start (y/n)?: ") == "y"
        nomad_sdk.start_live_channel(CHANNEL_ID, WAIT_FOR_START)   
    except:
        raise Exception("Live Channel failed to start")
def stop_live_channel_main():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to stop: ")
        WAIT_FOR_STOP = input("Do you want to wait for the channel to stop (y/n)?: ") == "y"


        nomad_sdk.stop_live_channel(CHANNEL_ID, WAIT_FOR_STOP)

    except:
        raise Exception("Live Channel failed to stop")


def delete_channel():
    CHANNEL_ID = input("Enter the Channel id of the channel you want to delete: ")
    DELETE_LIVE_INPUTS = input("Do you want to delete the inputs of the channel (y/n)?: ") == "y"

    try:
        nomad_sdk.delete_live_channel(CHANNEL_ID, DELETE_LIVE_INPUTS)


    except:
        raise Exception("Failed to delete Live Channel")    
def delete_input():
    INPUT_ID = input("Enter the input id of the input you want to delete: ")

    try:
        nomad_sdk.delete_live_input(INPUT_ID)

    except:
        raise Exception("Live Input failed to delete")

def get_live_outputs():
    try:
        OUTPUTS_RESPONSE = nomad_sdk.get_live_output_profiles()

        print(json.dumps(OUTPUTS_RESPONSE, indent=4))

    except:
        raise Exception("Getting live outputs failed")
    
def get_live_output():
    try:
        ID = input("Enter the id of the live output you want to get: ")

        OUTPUT_RESPONSE = nomad_sdk.get_live_output_profile(ID)

        print(json.dumps(OUTPUT_RESPONSE, indent=4))

    except:
        raise Exception("Getting live output failed")
    
def get_live_output_types():
    try:
        OUTPUT_TYPES_RESPONSE = nomad_sdk.get_live_output_types()

        print(json.dumps(OUTPUT_TYPES_RESPONSE, indent=4))

    except:
        raise Exception("Getting live output types failed")
    
def create_live_output():
    try:
        OUTPUT_TYPES = nomad_sdk.get_live_output_types()

        NAME = input("Enter the name of the output: ")
        TYPE_DESCRIPTION = input("Enter the type of output you want to create (Archive, LiveVodHls, MediaPackage, MediaStore, Rtmp, Rtp, RtpFec, S3): ")
        TYPE = next((OUTPUT_TYPE for OUTPUT_TYPE in OUTPUT_TYPES if OUTPUT_TYPE["description"] == TYPE_DESCRIPTION), None)
        IS_ACTIVE= input("Do you want to enable the output (y/n)?: ") == "y"
        AUDIO_BITRATE = int(input("Enter the audio bitrate of the output: ")) if input("Do you want to set a audio bitrate (y/n)?: ") == "y" else None
        OUTPUT_STREAM_KEY = input("Enter the output stream key of the output: ") if input("Do you want to set a output stream key (y/n)?: ") == "y" else None
        OUTPUT_URL = input("Enter the output url of the output: ") if input("Do you want to set a output url (y/n)?: ") == "y" else None
        SECONDARY_OUTPUT_STREAM_KEY = input("Enter the secondary output stream key of the output: ") if input("Do you want to set a secondary output stream key (y/n)?: ") == "y" else None
        SECONDARY_OUTPUT_URL = input("Enter the secondary output url of the output: ") if input("Do you want to set a secondary output url (y/n)?: ") == "y" else None
        VIDEO_BITRATE = int(input("Enter the video bitrate of the output: ")) if input("Do you want to set a video bitrate (y/n)?: ") == "y" else None
        VIDEO_BITRATE_MODE = input("Enter the video bitrate mode of the output (CBR, VBR): ") if input("Do you want to set a video bitrate mode (y/n)?: ") == "y" else None
        VIDEO_CODEC = input("Enter the video codec of the output (H264, H265): ") if input("Do you want to set a video codec (y/n)?: ") == "y" else None
        VIDEO_FRAMES_PER_SECOND = float(input("Enter the video frames per second of the output: ")) if input("Do you want to set a video frames per second (y/n)?: ") == "y" else None
        VIDEO_HEIGHT = int(input("Enter the video height of the output: ")) if input("Do you want to set a video height (y/n)?: ") == "y" else None
        VIDEO_WIDTH = int(input("Enter the video width of the output: ")) if input("Do you want to set a video width (y/n)?: ") == "y" else None

        OUTPUT_RESPONSE = nomad_sdk.create_live_output_profile(NAME, TYPE, IS_ACTIVE, AUDIO_BITRATE, OUTPUT_STREAM_KEY,
                                                       OUTPUT_URL, SECONDARY_OUTPUT_STREAM_KEY, SECONDARY_OUTPUT_URL,
                                                       VIDEO_BITRATE, VIDEO_BITRATE_MODE, VIDEO_CODEC, VIDEO_FRAMES_PER_SECOND,
                                                       VIDEO_HEIGHT, VIDEO_WIDTH)
        
        print(json.dumps(OUTPUT_RESPONSE, indent=4))

    except:
        raise Exception("Creating live output failed")
    
def update_live_output():
    try:
        OUTPUT_TYPES = nomad_sdk.get_live_output_types()

        ID = input("Enter the id of the output you want to update: ")
        NAME = input("Enter the name of the output: ") if input("Do you want to update the name (y/n)?: ") == "y" else None
        TYPE_DESCRIPTION = input("Enter the type of output you want to update (Archive, LiveVodHls, MediaPackage, MediaStore, Rtmp, Rtp, RtpFec, S3): ") if input("Do you want to update the type (y/n)?: ") == "y" else None
        TYPE = next((OUTPUT_TYPE for OUTPUT_TYPE in OUTPUT_TYPES if OUTPUT_TYPE["description"] == TYPE_DESCRIPTION), None)
        IS_ACTIVE= input("Do you want to enable the output (y/n)?: ") == "y"
        AUDIO_BITRATE = int(input("Enter the audio bitrate of the output: ")) if input("Do you want to update the audio bitrate (y/n)?: ") == "y" else None
        OUTPUT_STREAM_KEY = input("Enter the output stream key of the output: ") if input("Do you want to update the output stream key (y/n)?: ") == "y" else None
        OUTPUT_URL = input("Enter the output url of the output: ") if input("Do you want to update the output url (y/n)?: ") == "y" else None
        SECONDARY_OUTPUT_STREAM_KEY = input("Enter the secondary output stream key of the output: ") if input("Do you want to update the secondary output stream key (y/n)?: ") == "y" else None
        SECONDARY_OUTPUT_URL = input("Enter the secondary output url of the output: ") if input("Do you want to update the secondary output url (y/n)?: ") == "y" else None
        VIDEO_BITRATE = int(input("Enter the video bitrate of the output: ")) if input("Do you want to update the video bitrate (y/n)?: ") == "y" else None
        VIDEO_BITRATE_MODE = input("Enter the video bitrate mode of the output (CBR, VBR): ") if input("Do you want to update the video bitrate mode (y/n)?: ") == "y" else None
        VIDEO_CODEC = input("Enter the video codec of the output (H264, H265): ") if input("Do you want to update the video codec (y/n)?: ") == "y" else None
        VIDEO_FRAMES_PER_SECOND = float(input("Enter the video frames per second of the output: ")) if input("Do you want to update the video frames per second (y/n)?: ") == "y" else None
        VIDEO_HEIGHT = int(input("Enter the video height of the output: ")) if input("Do you want to update the video height (y/n)?: ") == "y" else None
        VIDEO_WIDTH = int(input("Enter the video width of the output: ")) if input("Do you want to update the video width (y/n)?: ") == "y" else None

        OUTPUT_RESPONSE = nomad_sdk.update_live_output_profile(ID, NAME, TYPE, IS_ACTIVE, AUDIO_BITRATE, OUTPUT_STREAM_KEY,
                                                       OUTPUT_URL, SECONDARY_OUTPUT_STREAM_KEY, SECONDARY_OUTPUT_URL,
                                                       VIDEO_BITRATE, VIDEO_BITRATE_MODE, VIDEO_CODEC, VIDEO_FRAMES_PER_SECOND,
                                                       VIDEO_HEIGHT, VIDEO_WIDTH)
        
        print(json.dumps(OUTPUT_RESPONSE, indent=4))

    except:
        raise Exception("Updating live output failed")
    
def delete_live_output():
    try:
        ID = input("Enter the id of the output you want to delete: ")

        nomad_sdk.delete_live_output_profile(ID)

    except:
        raise Exception("Deleting live output failed")
    
def get_live_output_profile_groups():
    try:
        OUTPUT_PROFILE_GROUPS_RESPONSE = nomad_sdk.get_live_output_profile_groups()

        print(json.dumps(OUTPUT_PROFILE_GROUPS_RESPONSE, indent=4))

    except:
        raise Exception("Getting live output profile groups failed")
    
def get_live_output_profile_group():
    try:
        ID = input("Enter the id of the output profile group you want to get: ")

        OUTPUT_PROFILE_GROUP_RESPONSE = nomad_sdk.get_live_output_profile_group(ID)

        print(json.dumps(OUTPUT_PROFILE_GROUP_RESPONSE, indent=4))

    except:
        raise Exception("Getting live output profile group failed")
    
def create_live_output_profile_group():
    try:
        NAME = input("Enter the name of the output profile group: ")
        IS_ENABLED = input("Do you want to enable the output profile group (y/n)?: ") == "y"
        MANIFEST_TYPE = input("Enter the manifest type of the output profile group (HLS, DASH, or BOTH): ")
        IS_DEFAULT_GROUP = input("Do you want to enable the default group (y/n)?: ") == "y"
        LIVE_OUTPUT_TYPE_ID = input("Enter the live output type id of the output profile group: ")
        ARCHIVE_LIVE_OUTPUT_PROFILE_ID = input("Enter the archive live output profile id of the output profile group: ") if input("Do you want to add an archive live output profile (y/n)?: ") == "y" else None
        LIVE_OUTPUT_PROFILE_IDS = [PROFILE_ID.strip() for PROFILE_ID in input("Enter the live output profile ids of the output profile group (separated by comma): ").split(",")]

        LIVE_OUTPUT_TYPES = nomad_sdk.get_live_output_types()
        LIVE_OUTPUT_TYPE = next(live_output_type for live_output_type in LIVE_OUTPUT_TYPES if live_output_type["id"] == LIVE_OUTPUT_TYPE_ID)
        ARCHIVE_LIVE_OUTPUT_PROFILE = None
        LIVE_OUTPUT_PROFILE = []

        LIVE_OUTPUTS = nomad_sdk.get_live_output_profiles()

        for live_output in LIVE_OUTPUTS:
            if live_output["id"] == ARCHIVE_LIVE_OUTPUT_PROFILE_ID:
                ARCHIVE_LIVE_OUTPUT_PROFILE = live_output
            
            if live_output["id"] in LIVE_OUTPUT_PROFILE_IDS:
                LIVE_OUTPUT_PROFILE.append(live_output)

        OUTPUT_PROFILE_GROUP_RESPONSE = nomad_sdk.create_live_output_profile_group(NAME, IS_ENABLED, MANIFEST_TYPE,
            IS_DEFAULT_GROUP, LIVE_OUTPUT_TYPE, ARCHIVE_LIVE_OUTPUT_PROFILE, LIVE_OUTPUT_PROFILE)

        print(json.dumps(OUTPUT_PROFILE_GROUP_RESPONSE, indent=4))

    except:
        raise Exception("Creating live output profile group failed")

def update_live_output_profile_group():
    try:
        ID = input("Enter the id of the output profile group you want to update: ")
        NAME = input("Enter the name of the output profile group: ") if input("Do you want to update the name (y/n)?: ") == "y" else None
        IS_ENABLED = input("Do you want to enable the output profile group (y/n)?: ") == "y"
        MANIFEST_TYPE = input("Enter the manifest type of the output profile group (HLS, DASH, or BOTH): ") if input("Do you want to update the manifest type (y/n)?: ") == "y" else None
        IS_DEFAULT_GROUP = input("Do you want to enable the default group (y/n)?: ") == "y"
        LIVE_OUTPUT_TYPE_ID = input("Enter the live output type id of the output profile group") if input("Do you want to update the live output type id (y/n)?: ") == "y" else None
        ARCHIVE_LIVE_OUTPUT_PROFILE_ID = input("Enter the archive live output profile id of the output profile group") if input("Do you want to update the archive live output profile id (y/n)?: ") == "y" else None
        LIVE_OUTPUT_PROFILE_IDS = [PROFILE_ID.strip() for PROFILE_ID in input("Enter the live output profile ids of the output profile group (separated by comma): ").split(",")] if input("Do you want to update the live output profile ids (y/n)?: ") == "y" else None

        LIVE_OUTPUT_TYPES = nomad_sdk.get_live_output_types()
        LIVE_OUTPUT_TYPE = next(live_output_type for live_output_type in LIVE_OUTPUT_TYPES if live_output_type["id"] == LIVE_OUTPUT_TYPE_ID) if LIVE_OUTPUT_TYPE_ID else None
        ARCHIVE_LIVE_OUTPUT_PROFILE = None
        LIVE_OUTPUT_PROFILE = []

        LIVE_OUTPUTS = nomad_sdk.get_live_output_profiles()

        for live_output in LIVE_OUTPUTS:
            if live_output["id"] == ARCHIVE_LIVE_OUTPUT_PROFILE_ID:
                ARCHIVE_LIVE_OUTPUT_PROFILE = live_output
            
            if LIVE_OUTPUT_PROFILE_IDS and live_output["id"] in LIVE_OUTPUT_PROFILE_IDS:
                LIVE_OUTPUT_PROFILE.append(live_output)

        if LIVE_OUTPUT_PROFILE == []:
            LIVE_OUTPUT_PROFILE = None

        OUTPUT_PROFILE_GROUP_RESPONSE = nomad_sdk.update_live_output_profile_group(ID, NAME, IS_ENABLED, MANIFEST_TYPE,
            IS_DEFAULT_GROUP, LIVE_OUTPUT_TYPE, ARCHIVE_LIVE_OUTPUT_PROFILE, LIVE_OUTPUT_PROFILE)

        print(json.dumps(OUTPUT_PROFILE_GROUP_RESPONSE, indent=4))

    except:
        raise Exception("Updating live output profile group failed")
    
def delete_live_output_profile_group():
    try:
        ID = input("Enter the id of the output profile group you want to delete: ")

        nomad_sdk.delete_live_output_profile_group(ID)

    except:
        raise Exception("Deleting live output profile group failed")

def get_live_operators_main():
    try:
        LIVE_OPERATORS_RESPONSE = nomad_sdk.get_live_operators()

        print(json.dumps(LIVE_OPERATORS_RESPONSE, indent=4))

    except:
        raise Exception("Getting live operators failed")
    
def get_live_operator_main():
    try:
        ID = input("Enter the id of the live operator you want to get: ")

        LIVE_OPERATOR_RESPONSE = nomad_sdk.get_live_operator(ID)

        print(json.dumps(LIVE_OPERATOR_RESPONSE, indent=4))

    except:
        raise Exception("Getting live operator failed")

def start_broadcast_main():
    try:
        CHANNEL_ID = input("Enter the channel id of the channel you want to start broadcasting: ")
        PREROLL_ASSET_ID = input("Enter the asset id of the preroll asset: ")
        POSTROLL_ASSET_ID = input("Enter the asset id of the postroll asset: ")
        LIVE_INPUT_ID = input("Enter the input id of the live input: ")
        RELATED_CONTENT_IDS = [RELATED_CONTENT_ID.strip() for RELATED_CONTENT_ID in input("Enter the related content ids of the related content (separated by comma): ").split(",") if RELATED_CONTENT_ID.strip()]
        TAGS_IDS = [TAG_ID.strip() for TAG_ID in input("Enter the tags ids of the tags (separated by comma): ").split(",") if TAG_ID.strip()]


        START_BROADCAST_RESPONSE = nomad_sdk.start_broadcast(CHANNEL_ID, PREROLL_ASSET_ID, 
                                                   POSTROLL_ASSET_ID, LIVE_INPUT_ID, 
                                                   RELATED_CONTENT_IDS, TAGS_IDS)

        print(json.dumps(START_BROADCAST_RESPONSE, indent=4))

    except:
        raise Exception("Broadcast failed to start")
def cancel_broadcast_main():
    try:
        ID = input("Enter the id of the broadcast you want to cancel: ")

        nomad_sdk.cancel_broadcast(ID)

    except:
        raise Exception("Broadcast failed to cancel")
    
def stop_broadcast_main():
    try:
        ID = input("Enter the id of the broadcast you want to stop: ")

        nomad_sdk.stop_broadcast(ID)


    except:
        raise Exception("Broadcast failed to stop")
    
def get_completed_segments_main():
    try:
        ID = input("Enter the id of the live operator you want to get the segments from: ")

        SEGMENTS_RESPONSE = nomad_sdk.get_completed_segments(ID)

        print(json.dumps(SEGMENTS_RESPONSE, indent=4))

    except:
        raise Exception("Getting segments failed")


def start_segment_main():
    try:
        ID = input("Enter the id of the segment you want to start: ")

        nomad_sdk.start_segment(ID)

    except:
        raise Exception("Segment failed to start")
    
def cancel_segment_main():
    try:
        ID = input("Enter the id of the segment you want to cancel: ")


        nomad_sdk.cancel_segment(ID)


    except:
        raise Exception("Segment failed to cancel")


def complete_segment_main():
    try:
        ID = input("Enter the id of the segment you want to complete: ")
        RELATED_CONTENT_IDS = [RELATED_CONTENT_ID.strip() for RELATED_CONTENT_ID in input("Enter the related content ids of the related content (separated by comma): ").split(",") if RELATED_CONTENT_ID.strip()]
        TAGS_IDS = [TAG_ID.strip() for TAG_ID in input("Enter the tags ids of the tags (separated by comma): ").split(",") if TAG_ID.strip()]


        nomad_sdk.complete_segment(ID, RELATED_CONTENT_IDS, TAGS_IDS)


    except:
        raise Exception("Segment failed to complete")


if __name__ == "__main__":
    while True:
        print("Do you want to get live channels, get a live channel, live channel refresh, create a live "\
              "channel, clip a live channel, get next event, start output tracking, record a live channel from "\
              "hls artifacts, get a live channel participant token, update a live channel, "\
              "get live inputs, get a live input, create a live input, update a live input, add an asset "\
              "schedule event, get an asset schedule event, update an asset schedule event, remove an asset "\
              "schedule event, move a schedule event, start a live channel, stop a live channel, "\
              "add a live input schedule event, get a live input schedule event, update a live input schedule "\
              "event, remove a live input from a channel, delete a live channel, delete a live input, get outputs, "\
              "get output, get output types, create output, update output, delete output, get output groups, get output "\
              "group, create output group, update output group, delete output group, get all operators, get a specific operator, "\
              "start a broadcast, cancel a broadcast, stop a broadcast, get all completed segments, start a segment, "\
              "cancel a segment, complete a segment, or exit")
        USER_INPUT = input("Enter get channels, get channel, channel refresh, clip channel, create channel, "\
                           "clip channel, get next, start tracking, record channel, get participant token, "\
                           "update channel, get inputs, get input, "\
                           "create input, update input, add event, get event, update event, remove event, "\
                           "move event, start channel, stop channel, add input, get input event, update input "\
                           "event, remove input, delete channel, delete input, get outputs, get output, get "\
                           "output types, create output, update output, delete output, get output groups, get "\
                           "output group, create output group, update output group, delete output group, get "\
                           "operators, get operator, start broadcast, cancel broadcast, stop broadcast, get "\
                           "segments, start segment, cancel segment, complete segment, or exit for each option above respectivly: ")
        
        if USER_INPUT == "get channels":
            get_channels_main()

        elif USER_INPUT == "get channel":
            get_channel_main()
        
        elif USER_INPUT == "get inputs":
            inputs_main()

        elif USER_INPUT == "get input":
            input_main()

        elif USER_INPUT == "channel refresh":
            live_channel_refresh_main()
        
        elif USER_INPUT == "create channel":
            create_live_channel_main()

        elif USER_INPUT == "clip channel":
            clip_live_channel_main()

        elif USER_INPUT == "get next":
            get_next_event_main()

        elif USER_INPUT == "start tracking":
            start_output_tracking_main()

        elif USER_INPUT == "record channel":
            record_live_channel_from_hls_artifacts_main()

        elif USER_INPUT == "get participant token":
            get_live_channel_participant_token_main()

        elif USER_INPUT == "create input":
            create_live_input_main()

        elif USER_INPUT == "update channel":
            update_live_channel_main()

        elif USER_INPUT == "update input":
            update_live_input_main()

        elif USER_INPUT == "add event":
            add_asset_schedule_event_to_channel()

        elif USER_INPUT == "get event":
            get_asset_schedule_event()

        elif USER_INPUT == "update event":
            update_asset_schedule_event()

        elif USER_INPUT == "remove event":
            remove_asset_schedule_event_from_channel()

        elif USER_INPUT == "move event":
            move_asset_schedule_event_in_channel()

        elif USER_INPUT == "start channel":
            start_live_channel_main()

        elif USER_INPUT == "stop channel":
            stop_live_channel_main()

        elif USER_INPUT == "add input":
            add_live_input_to_live_channel()

        elif USER_INPUT == "get input event":
            get_live_input_schedule_event()

        elif USER_INPUT == "update input event":
            update_live_input_schedule_event()

        elif USER_INPUT == "remove input":
            remove_live_input_from_live_channel()

        elif USER_INPUT == "delete channel":
            delete_channel()
        
        elif USER_INPUT == "delete input":
            delete_input()

        elif USER_INPUT == "get outputs":
            get_live_outputs()

        elif USER_INPUT == "get output":
            get_live_output()

        elif USER_INPUT == "get output types":
            get_live_output_types()

        elif USER_INPUT == "create output":
            create_live_output()

        elif USER_INPUT == "update output":
            update_live_output()

        elif USER_INPUT == "delete output":
            delete_live_output()

        elif USER_INPUT == "get output groups":
            get_live_output_profile_groups()

        elif USER_INPUT == "get output group":
            get_live_output_profile_group()

        elif USER_INPUT == "create output group":
            create_live_output_profile_group()

        elif USER_INPUT == "update output group":
            update_live_output_profile_group()

        elif USER_INPUT == "delete output group":
            delete_live_output_profile_group()

        elif USER_INPUT == "get operators":
            get_live_operators_main()

        elif USER_INPUT == "get operator":
            get_live_operator_main()

        elif USER_INPUT == "start broadcast":
            start_broadcast_main()

        elif USER_INPUT == "cancel broadcast":
            cancel_broadcast_main()

        elif USER_INPUT == "stop broadcast":
            stop_broadcast_main()

        elif USER_INPUT == "get segments":
            get_completed_segments_main()

        elif USER_INPUT == "start segment":
            start_segment_main()

        elif USER_INPUT == "cancel segment":
            cancel_segment_main()

        elif USER_INPUT == "complete segment":
            complete_segment_main()

        elif USER_INPUT == "exit":
            break
            
        else:
            print("Invalid input") 

