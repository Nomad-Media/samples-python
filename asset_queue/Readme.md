## Prerequisites

- Pip

> 📘 Note
> 
> You can download pip [here](https://pip.pypa.io/en/stable/installation/).

## Nomad SDK PIP

To learn how to download and setup the nomad sdk pip, go to [Nomad SDK PIP](https://github.com/Nomad-Media/nomad-sdk/tree/main/nomad-sdk-pip).

## Add Downloads To Queue

To add assets to your download queue, enter 1 when prompted. Then enter the asset ids separated by commas and, optionally, whether to download the proxy version.

## Add Uploads To Queue

To add files to your upload queue, enter 2 when prompted. For each file, enter the file name, file size and chunk size and, optionally, the mime type, destination folder id and upload overwrite option (continue, replace or cancel). This only registers the uploads; it does not send the file bytes.

## Cancel Transfer

To cancel a transfer, enter 3 when prompted. Then enter the transfer direction (uploads or downloads) and the transfer id.

## Clear Transfer History

To clear your transfer history, enter 4 when prompted. Then, optionally, enter the direction to clear (Upload, Download or All).

## Delete Transfers

To delete transfers from your queue, enter 5 when prompted. Then enter the transfer direction (uploads or downloads) and the transfer ids separated by commas.

## Get Transfer

To get a transfer, enter 6 when prompted. Then enter the transfer direction (uploads or downloads) and the transfer id.

## Get Transfers

To get your transfers, enter 7 when prompted. Then, optionally, enter the direction (Upload, Download or All), the statuses separated by commas, the page size, the cursor, whether to return the oldest transfers first, the field to sort by and whether to sort descending.

## Get Transfers Summary

To get a summary of your transfers, enter 8 when prompted.

## Requeue Transfer

To requeue a finished transfer, enter 9 when prompted. Then enter the transfer direction (uploads or downloads) and the transfer id.

## Update Transfer

To update a transfer, enter 10 when prompted. Then enter the transfer direction (uploads or downloads) and the transfer id and, optionally, the transfer status, complete percentage, bytes transferred, error message and bytes total.
