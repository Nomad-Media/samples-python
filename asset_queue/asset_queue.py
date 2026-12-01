import sys, os
sys.path.append(os.path.realpath('./nomad-samples'))

from nomad_media_pip.src.nomad_sdk import Nomad_SDK
from config import config

nomad_sdk = Nomad_SDK(config)

import json

def add_downloads_to_queue():
    try:
        IDS = input("Enter the asset ids (separated by comma): ").split(",")
        DOWNLOAD_PROXY = (input("Do you want to download the proxy version? (y/n): ") == "y") if input("Do you want to enter download proxy? (y/n): ") == "y" else None

        print(json.dumps(nomad_sdk.add_downloads_to_queue(IDS, DOWNLOAD_PROXY), indent=4))
    except Exception as e:
        print(e)

def add_uploads_to_queue():
    try:
        ITEMS = []
        while True:
            ITEM = {
                "fileName": input("Enter the file name: "),
                "fileSize": int(input("Enter the file size (in bytes): ")),
                "chunkSize": int(input("Enter the chunk size (in bytes, e.g. 8388608): "))
            }

            if input("Do you want to enter a mime type? (y/n): ") == "y":
                ITEM["mimeType"] = input("Enter the mime type: ")
            if input("Do you want to enter a destination folder id? (y/n): ") == "y":
                ITEM["destinationFolderId"] = input("Enter the destination folder id: ")
            if input("Do you want to enter an upload overwrite option? (y/n): ") == "y":
                ITEM["uploadOverwriteOption"] = input("Enter the upload overwrite option (continue, replace, cancel): ")

            ITEMS.append(ITEM)

            if input("Do you want to add another file? (y/n): ") != "y":
                break

        print(json.dumps(nomad_sdk.add_uploads_to_queue(ITEMS), indent=4))
    except Exception as e:
        print(e)

def cancel_transfer():
    try:
        DIRECTION = input("Enter the transfer direction (uploads, downloads): ")
        TRANSFER_ID = input("Enter the transfer id: ")

        print(json.dumps(nomad_sdk.cancel_transfer(DIRECTION, TRANSFER_ID), indent=4))
    except Exception as e:
        print(e)

def clear_transfer_history():
    try:
        DIRECTION = input("Enter the direction (Upload, Download, All): ") if input("Do you want to enter a direction? (y/n): ") == "y" else None

        print(json.dumps(nomad_sdk.clear_transfer_history(DIRECTION), indent=4))
    except Exception as e:
        print(e)

def delete_transfers():
    try:
        DIRECTION = input("Enter the transfer direction (uploads, downloads): ")
        IDS = input("Enter the transfer ids (separated by comma): ").split(",")

        print(json.dumps(nomad_sdk.delete_transfers(DIRECTION, IDS), indent=4))
    except Exception as e:
        print(e)

def get_transfer():
    try:
        DIRECTION = input("Enter the transfer direction (uploads, downloads): ")
        TRANSFER_ID = input("Enter the transfer id: ")

        print(json.dumps(nomad_sdk.get_transfer(DIRECTION, TRANSFER_ID), indent=4))
    except Exception as e:
        print(e)

def get_transfers():
    try:
        DIRECTION = input("Enter the direction (Upload, Download, All): ") if input("Do you want to enter a direction? (y/n): ") == "y" else None
        STATUSES = input("Enter the statuses (separated by comma) (Queued, Downloading, Uploading, Error, Complete, Cancelled): ").split(",") if input("Do you want to enter statuses? (y/n): ") == "y" else None
        PAGE_SIZE = int(input("Enter the page size: ")) if input("Do you want to enter a page size? (y/n): ") == "y" else None
        CURSOR = input("Enter the cursor (nextPageOffset): ") if input("Do you want to enter a cursor? (y/n): ") == "y" else None
        OLDEST_FIRST = (input("Do you want the oldest transfers first? (y/n): ") == "y") if input("Do you want to enter oldest first? (y/n): ") == "y" else None
        SORT_BY = input("Enter the field to sort by (e.g. queueDate, transferStatus, assetTitle): ") if input("Do you want to enter a sort by field? (y/n): ") == "y" else None
        SORT_DESCENDING = (input("Do you want to sort descending? (y/n): ") == "y") if input("Do you want to enter sort descending? (y/n): ") == "y" else None

        print(json.dumps(nomad_sdk.get_transfers(DIRECTION, STATUSES, PAGE_SIZE, CURSOR, OLDEST_FIRST, SORT_BY, SORT_DESCENDING), indent=4))
    except Exception as e:
        print(e)

def get_transfers_summary():
    try:
        print(json.dumps(nomad_sdk.get_transfers_summary(), indent=4))
    except Exception as e:
        print(e)

def requeue_transfer():
    try:
        DIRECTION = input("Enter the transfer direction (uploads, downloads): ")
        TRANSFER_ID = input("Enter the transfer id: ")

        print(json.dumps(nomad_sdk.requeue_transfer(DIRECTION, TRANSFER_ID), indent=4))
    except Exception as e:
        print(e)

def update_transfer():
    try:
        DIRECTION = input("Enter the transfer direction (uploads, downloads): ")
        TRANSFER_ID = input("Enter the transfer id: ")
        TRANSFER_STATUS = input("Enter the transfer status (Queued, Downloading, Uploading, Error, Complete, Cancelled): ") if input("Do you want to enter a transfer status? (y/n): ") == "y" else None
        COMPLETE_PERCENTAGE = int(input("Enter the complete percentage (0-100): ")) if input("Do you want to enter a complete percentage? (y/n): ") == "y" else None
        BYTES_TRANSFERRED = int(input("Enter the bytes transferred: ")) if input("Do you want to enter bytes transferred? (y/n): ") == "y" else None
        ERROR_MESSAGE = input("Enter the error message: ") if input("Do you want to enter an error message? (y/n): ") == "y" else None
        BYTES_TOTAL = int(input("Enter the bytes total: ")) if input("Do you want to enter bytes total? (y/n): ") == "y" else None

        print(json.dumps(nomad_sdk.update_transfer(DIRECTION, TRANSFER_ID, TRANSFER_STATUS, COMPLETE_PERCENTAGE, BYTES_TRANSFERRED, ERROR_MESSAGE, BYTES_TOTAL), indent=4))
    except Exception as e:
        print(e)

functions = {
    "1": add_downloads_to_queue,
    "2": add_uploads_to_queue,
    "3": cancel_transfer,
    "4": clear_transfer_history,
    "5": delete_transfers,
    "6": get_transfer,
    "7": get_transfers,
    "8": get_transfers_summary,
    "9": requeue_transfer,
    "10": update_transfer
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
