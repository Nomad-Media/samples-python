from nomad_media_pip.src.nomad_sdk import Nomad_SDK
from config import config

nomad_sdk = Nomad_SDK(config)

def get_optional_tracking_ids():
    LIVE_CHANNEL_ID = input("Enter the live channel id (press enter to skip): ") or None
    CONTENT_ID = input("Enter the content id (press enter to skip): ") or None
    PROFILE_ID = input("Enter the profile id (press enter to skip): ") or None
    return LIVE_CHANNEL_ID, CONTENT_ID, PROFILE_ID

def track_video_seconds():
    ASSET_ID = input("Enter the asset id of the video you want to track: ")
    SECONDS = input("How many seconds do you want the video beacon progress tracking data?: ")
    LIVE_CHANNEL_ID, CONTENT_ID, PROFILE_ID = get_optional_tracking_ids()

    print("Tracking video with seconds")
    nomad_sdk.get_video_tracking(ASSET_ID, 0, int(SECONDS), LIVE_CHANNEL_ID, CONTENT_ID, PROFILE_ID)
    print("Tracking video success")

def track_video_quartile():
    ASSET_ID = input("Enter the asset id of the video you want to track: ")
    QUARTILE = input("Enter the quartile you want to track: ")
    LIVE_CHANNEL_ID, CONTENT_ID, PROFILE_ID = get_optional_tracking_ids()

    ORDINAL = ["first", "second", "third", "fourth"]
    print(f"Tracking {ORDINAL[int(QUARTILE) - 1]} quartile")
    nomad_sdk.get_video_tracking(ASSET_ID, int(QUARTILE), None, LIVE_CHANNEL_ID, CONTENT_ID, PROFILE_ID)
    print("Tracking video success")

def track_video_hidden():
    ASSET_ID = input("Enter the asset id of the video you want to track: ")
    LIVE_CHANNEL_ID, CONTENT_ID, PROFILE_ID = get_optional_tracking_ids()

    print("Hiding video tracking")
    nomad_sdk.get_video_tracking(ASSET_ID, 5, None, LIVE_CHANNEL_ID, CONTENT_ID, PROFILE_ID)
    print("Hiding video tracking success")

if __name__ == "__main__":
    AUTH_TOKEN = input("Enter your authentication token: ")

    while True:
        USER_INPUT = input("Enter seconds, quartile, or hidden for each how you want "\
                      "to track your video, or exit to exit: ")
        if USER_INPUT == "seconds":
            track_video_seconds()
        elif USER_INPUT == "quartile":
            track_video_quartile()
        elif USER_INPUT == "hidden":
            track_video_hidden()
        elif USER_INPUT == "exit":
            break
        else:
            print("Invalid input")