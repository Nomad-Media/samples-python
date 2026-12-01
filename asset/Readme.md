## Prerequisites

- Pip

> 📘 Note
> 
> You can download pip [here](https://pip.pypa.io/en/stable/installation/).

## Nomad SDK PIP

To learn how to download and setup the nomad sdk pip, go to [Nomad SDK PIP](https://github.com/Nomad-Media/nomad-sdk/tree/main/nomad-sdk-pip).

## Archive Asset

To archive an asset, enter 1 when prompted. Then enter the id of the asset you want to archive.

![](images/archive-asset.png)

> 📘 Note
> 
> For more information about the API call used got to [Archives Asset](https://developer.nomad-cms.com/docs/archive-asset)

## Auto Clip Asset

To automatically clip an asset, enter 43 when prompted. Then enter the id of the asset you want clipped and whether or not to run the auto clip as a background job. Optionally, add clip options: the title, output folder id, tags, collections, related content, internal master manifest url, similarity threshold override, and whether or not to do a full scan and submit the clip job.

> 📘 Note
> 
> For more information about the API call used got to [Auto Clip Asset](https://developer.nomad-cms.com/docs/auto-clip-asset)

## Build Media

To build media, enter 2 when prompted. Then enter the source(s), each with a source asset id, start time code, and end time code, and the id of the destination folder. Optionally, enter the title, tags, collections, related contents, video bitrate, and the id of each audio track.

> 📘 Note
> 
> For more information about the API call used got to [Build Media](https://developer.nomad-cms.com/docs/build-media)

## Clip Asset

To clip an asset, enter 3 when prompted. Then enter the id of the asset you want clipped, the start and end time code of the clip, the title of the clip, and the id of the folder where you want the clip to be saved to. Optionally, add any tags, collections, related content to the clip and the video bitrate and the id of each audio track. Then enter whether or not to use HLS segment based clipping.

![](images/clip-asset.png)

> 📘 Note
> 
> For more information about the API call used got to [Clips Asset](https://developer.nomad-cms.com/docs/clip-asset)

## Copy Asset

To copy an asset, enter 4 when prompted. Then enter the id of the asset you want to copy, the id of the folder you want the asset copied to, and optionally, enter the batch action, content definition id, schema name, and whether or not to have the resolver exempt.

![](images/copy-asset.png)

> 📘 Note
> 
> For more information about the API call used got to [Copy Asset](https://developer.nomad-cms.com/docs/copy-asset)

## Create Annotation

To create an annotation, enter 5 when prompted. Then enter the id of the asset you want annotated, the start time code, and optionally the end time code, title, summary, description, content id, and image url.

![](images/create-annotation.png)

> 📘 Note
> 
> For more information about the API call used got to [Create Annotation](https://developer.nomad-cms.com/docs/create-annotation)

## Create Asset Ad Break

To create an asset ad break, enter 6 when prompted. Then enter the id of the asset you want to put the ad break in. Then optionally, enter the time code of the ad break and the tags and/or labels for the ad break.

![](images/create-asset-ad-break.png)

> 📘 Note
> 
> For more information about the API call used got to [Create Asset Ad Break](https://developer.nomad-cms.com/docs/create-asset-ad-break)

## Create Folder Asset

To create a folder asset, enter 7 when prompted. Then enter the id of the folder you want the folder to be created in and the name of the folder.

![](images/create-folder-asset.png)

> 📘 Note
> 
> For more information about the API call used got to [Create Folder Asset](https://developer.nomad-cms.com/docs/create-folder-asset)

## Create Placeholder Asset

To create a placeholder asset, enter 8 when prompted. Then enter the folder you want the asset to be created in and the name of the placeholder asset.

![](images/create-placeholder-asset.png)

> 📘 Note
> 
> For more information about the API call used got to [Create Placeholder Asset](https://developer.nomad-cms.com/docs/create-placeholder-asset)

## Create Screenshot at Time Code

To create a screenshot at a time code, enter 9 when prompted. Then enter the id of the asset you want to create the screenshot in and the time code of the screenshot.

![](images/create-screenshot.png)

> 📘 Note
> 
> For more information about the API call used got to [Create Screenshot At Timecode](https://developer.nomad-cms.com/docs/create-screenshot-at-timecode)

## Delete Annotation

To delete an annotation, enter 10 when prompted. Then enter the id of the asset that the annotation is in and the id of the annotation.

![](images/delete-annotation.png)

> 📘 Note
> 
> For more information about the API call used got to [Delete Annotation](https://developer.nomad-cms.com/docs/delete-annotation)

## Delete Asset

To delete an asset, enter 11 when prompted. Then enter the id of the asset to be deleted.

![](images/delete-asset.png)

> 📘 Note
> 
> For more information about the API call used got to [Delete Asset](https://developer.nomad-cms.com/docs/delete-asset)

## Delete Asset Ad Break

To delete an asset ad break, enter 12 when prompted. Then enter the id of the asset the ad break is in and the id of the ad break.

![](images/delete-asset-ad-break.png)

> 📘 Note
> 
> For more information about the API call used got to [Delete Asset Ad Break](https://developer.nomad-cms.com/docs/delete-asset-ad-break)

## Download Archive Asset

To download an archive of an asset, enter 13 when prompted. Then enter the id of the asset you want to download. If the api type is admin, you can optionally enter the file name and whether or not to download a proxy.

![](images/download-archive-asset.png)

> 📘 Note
> 
> For more information about the API call used got to [Download Archive Asset](https://developer.nomad-cms.com/docs/download-archive-asset)

## Duplicate Asset

To duplicate an asset, enter 14 when prompted. Then enter the id of the asset you want to duplicate.

![](images/duplicate-asset.png)

> 📘 Note
> 
> For more information about the API call used got to [Duplicate Asset](https://developer.nomad-cms.com/docs/duplicate-asset)

## Get Annotations

To get all of the annotations in an asset, enter 15 when prompted. Then enter the id of the asset that you want to get the annotations of.

![](images/get-annotations.png)

> 📘 Note
> 
> For more information about the API call used got to [Get Annotations](https://developer.nomad-cms.com/docs/get-annotations)

## Get Asset

To get an asset, enter 16 when prompted. Then enter the id of the asset you want to get.

![](images/get-asset.png)

> 📘 Note
> 
> For more information about the API call used got to [Get Asset](https://developer.nomad-cms.com/docs/get-asset)

## Get Asset Ad Breaks

To get all of the asset ad breaks in an asset, enter 17 when prompted. Then enter the id of the asset that you want to get the asset ad breaks of.

![](images/get-asset-ad-breaks.png)

> 📘 Note
> 
> For more information about the API call used got to [Get Asset Ad Break](https://developer.nomad-cms.com/docs/get-asset-ad-breaks)

## Get Asset Child Nodes

To get the child nodes of an asset, enter 18 when prompted. Then enter the id of the asset, the id of the folder, the sort column, whether or not to sort in descending order, the page index, and the page size.

> 📘 Note
> 
> For more information about the API call used got to [Get Asset Child Nodes](https://developer.nomad-cms.com/docs/get-asset-child-nodes)

## Get Asset Details

To get the details of an asset, enter 19 when prompted. Then enter the id of the asset you want to get the details of.

![](images/get-asset-details.png)

> 📘 Note
> 
> For more information about the API call used got to [Get Asset Details](https://developer.nomad-cms.com/docs/get-asset-details)

## Get Asset Manifest With Cookies

To get the asset manifest with cookies, enter 20 when prompted. Then enter the id of the the asset you want to get the cookies of and the id of the cookie.

![](images/get-asset-manifest.png)

> 📘 Note
> 
> For more information about the API call used got to [Get Asset Manifest With Cookies](https://developer.nomad-cms.com/docs/get-asset-manifest-with-cookies)

## Get Asset Metadata Summary

To get the metadata summary of an asset, enter 21 when prompted. Then enter the id of the asset you want to get the metadata summary of.

![](images/get-asset-metadata-summary.png)

> 📘 Note
> 
> For more information about the API call used got to [Get Asset Metadata Summary](https://developer.nomad-cms.com/docs/get-asset-metadata-summary)

## Get Asset Parent Folders

To get the parent folders of an asset, enter 22 when prompted. Then enter the id of the asset you want to get the parent folders of.

![](images/get-asset-parent-folders.png)

> 📘 Note
> 
> For more information about the API call used got to [Get Asset Parent Folders](https://developer.nomad-cms.com/docs/get-asset-parent-folders)

## Get Asset Screenshot Details

To get the details of an asset screenshot, enter 23 when prompted. Then enter the id of the asset, the id of the segment, and the id of the screenshot you want to get the details of.

> 📘 Note
> 
> For more information about the API call used got to [Get Asset Screenshot Details](https://developer.nomad-cms.com/docs/get-asset-screenshot-details)

## Get Asset Segment Details

To get the details of an asset segment, enter 24 when prompted. Then enter the id of the asset and the id of the segment you want to get the details of.

> 📘 Note
> 
> For more information about the API call used got to [Get Asset Segment Details](https://developer.nomad-cms.com/docs/get-asset-segment-details)

## Get User Upload Parts

To get the parts of a user upload, enter 25 when prompted. Then enter the id of the user upload you want to get the parts of.

![](images/get-user-upload-parts.png)

> 📘 Note
> 
> For more information about the API call used got to [Get User Upload Parts](https://developer.nomad-cms.com/docs/get-user-upload-parts)

## Get User Uploads

To get the uploads of a user, enter 26 when prompted. Then enter whether or not you want to include completed uploads.

![](images/get-user-uploads.png)

> 📘 Note
> 
> For more information about the API call used got to [Get User Uploads](https://developer.nomad-cms.com/docs/get-user-uploads)

## Import Annotations

To import annotations, enter 27 when prompted. Then enter the id of the asset you want to import the annotations of and the start and end time code of the annotation. Then optionally, you can add more annotations.

![](images/import-annotations.png)

> 📘 Note
> 
> For more information about the API call used got to [Import Annotation](https://developer.nomad-cms.com/docs/import-annotations)

## Index Asset

To index an asset, enter 28 when prompted. Then enter the id of the asset you want to index.

![](images/index-asset.png)

> 📘 Note
> 
> For more information about the API call used got to [Index Asset](https://developer.nomad-cms.com/docs/index-asset)

## Local Restore Asset

To locally restore an asset, enter 29 when prompted. Then enter the id of the asset you want to restore. Optionally, enter the profile and the source asset ids.

> 📘 Note
> 
> For more information about the API call used got to [Local Restore Asset](https://developer.nomad-cms.com/docs/local-restore-asset)

## Move Asset

To move an asset, enter 30 when prompted. Then enter the id of the asset you want to move, and the id of the folder you want to move the asset to. Optionally, enter the new name of the asset, the batch action, content definition id, schema name, and whether or not to have the resolver exempt.

![](images/move-asset.png)

> 📘 Note
> 
> For more information about the API call used got to [Move Asset](https://developer.nomad-cms.com/docs/move-asset)

## Record Asset Tracking Beacon

To record an asset tracking beacon, enter 31 when prompted. Then enter the id of the asset you want to get the recording tracking beacon of, the tracking event of the beacon, the id of the live channel, optionally the id of the content, the seconds, and optionally the id of the profile.

![](images/record-asset-tracking-beacon.png)

> 📘 Note
> 
> For more information about the API call used got to [Record Asset Tracking Beacon](https://developer.nomad-cms.com/docs/record-asset-tracking-beacon)

## Register Asset

To register an asset, enter 32 when prompted. Then enter the id of the asset, the id of the parent, the bucket name, and the object key. Optionally, enter the display object key, e tag, tag ids, collection ids, related content ids, sequencer, asset status, storage class, asset type, content length, storage event name, created date, and storage source ip address. Then enter whether or not to start the media processor and whether or not to delete missing assets. Optionally, add custom attributes as key/value pairs.

> 📘 Note
> 
> For more information about the API call used got to [Register Asset](https://developer.nomad-cms.com/docs/register-asset)

## Reprocess Asset

To reprocess an asset, enter 33 when prompted. Then enter the ids of the asset you want to reprocess.

![](images/reprocess-asset.png)

> 📘 Note
> 
> For more information about the API call used got to [Reprocess Asset](https://developer.nomad-cms.com/docs/reprocess-asset)

## Restore Asset

To restore an asset, enter 34 when prompted. Then enter the id of the asset you want to restore.

![](images/restore-asset.png)

> 📘 Note
> 
> For more information about the API call used got to [Restore Asset](https://developer.nomad-cms.com/docs/restore-asset)

## Share Asset

To share an asset, enter 35 when prompted. Then enter the id of the asset you want to share, the id(s) of the nomad and/or external users you want to share the asset with, and the duration you want to share the asset for.

![](images/share-asset.png)

> 📘 Note
> 
> For more information about the API call used got to [Share Asset](https://developer.nomad-cms.com/docs/share-asset)

## Start Workflow

To start a workflow, enter 36 when prompted. Then enter the key and value of each action argument and the id(s) you want to start the workflow of.

![](images/start-workflow.png)

> 📘 Note
> 
> For more information about the API call used got to [Start Workflow](https://developer.nomad-cms.com/docs/start-workflow)

## Transcribe Asset

To transcribe an asset, enter 37 when prompted. Then enter the id of the asset you want to transcribe and the id of the transcript. Optionally, add transcript entries, each with a start time code and content.

> 📘 Note
> 
> For more information about the API call used got to [Transcribe Asset](https://developer.nomad-cms.com/docs/transcribe-asset)

## Update Annotation

To update an annotation, enter 38 when prompted. Then enter the id of the asset the annotation is in and the id of the annotation. Optionally, enter the start time code, end time code, title, summary, description, content id, and image url.

![](images/update-annotation.png)

> 📘 Note
> 
> For more information about the API call used got to [Update Annotation](https://developer.nomad-cms.com/docs/update-annotation)

## Update Asset

To update an asset, enter 39 when prompted. Then enter the id of the asset you want to update and the display name, display date, available start date, available end date, and/or any additional properties you want to update. Optionally, enter whether or not the available start date and available end date are specified.

![](images/update-asset.png)

> 📘 Note
> 
> For more information about the API call used got to [Update Asset](https://developer.nomad-cms.com/docs/update-asset)

## Update Asset Ad Break

To update an asset ad break, enter 40 when prompted. Then enter the id of the asset the ad break to be updated is in and the id of the asset ad break.

![](images/update-asset-ad-break.png)

> 📘 Note
> 
> For more information about the API call used got to [Update Asset Ad Break](https://developer.nomad-cms.com/docs/update-asset-ad-break)

## Update Asset Language

To update an asset's language, enter 41 when prompted. Then enter the id of the asset you want to update the language of and the id of the language you want to change the asset's language to.

![](images/update-asset-language.png)

> 📘 Note
> 
> For more information about the API call used got to [Update Asset Language](https://developer.nomad-cms.com/docs/update-asset-language)

## Update Asset Security

To update an asset's security, enter 42 when propted. Then enter the id of the asset you want to update the security of, whether or not you want to inherit the security of the parent, the security group(s) and user(s), and whether or not to clear the public expiration date.

![](images/update-asset-security.png)

> 📘 Note
> 
> For more information about the API call used got to [Update Asset Security](https://developer.nomad-cms.com/docs/update-asset-security)
