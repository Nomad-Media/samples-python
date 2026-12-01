## Prerequisites

- Pip

> 📘 Note
> 
> You can download pip [here](https://pip.pypa.io/en/stable/installation/).

## Nomad SDK PIP

To learn how to download and setup the nomad sdk pip, go to [Nomad SDK PIP](https://github.com/Nomad-Media/nomad-sdk/tree/main/nomad-sdk-pip).

## Add Tag or Collection

To add a tag or collection to a content enter add tag/collection when prompted. Then, enter whether you want to create a tag or collection by inputting tag or collection. Next, enter the content id of the asset you add, the content definition, and the name of the tag/collection. Finally enter the tag id and false for creating a new tag/collection if you want to add an existing tag or collection or leave the tag id blank and true for creating a new tag/collection.

![](images/add-tag-or-collection.png)

> 📘 Note
> 
> For more information about the API call used go to [Add Tag or Collection](https://developer.nomad-cms.com/docs/add-tag-or-collection)

## Create Tag or Collection

To create a tag or collection, enter create tag/collection when prompted. Then enter whether you want to create a tag or collection and the name of the tag/collection.

![](images/create-tag-or-collection.png)

> 📘 Note
> 
> For more information about the API call used go to [Create Tag or Collection](https://developer.nomad-cms.com/docs/create-tag-or-collection)

## Get Tag or Collection

To get a tag or collection, enter whether you want to get a tag or collection, and the id of the tag/collection.

![](images/get-tag-or-collection.png)

> 📘 Note
> 
> For more information about the API call used go to [Get Tag or Collection](https://developer.nomad-cms.com/docs/get-tag-or-collection)

## Remove Tag or Collection

To remove a tag or collection from a content, enter remove tag/collection. Then enter if you want to remove a tag or collection, the id of the tag/collection, the id of the content you want to remove the tag/collection from, and the content definition of the content.

![](images/remove-tag-or-collection.png)

> 📘 Note
> 
> For more information about the API call used go to [Remove Tag or Collection](https://developer.nomad-cms.com/docs/remove-tag-or-collection)

## Delete Tag or Collection

To delete a tag or collection enter delete tag/collection when prompted. Then, enter whether you want to create a tag or collection by inputting tag or collection. Next, enter the content id of the asset you add, the tag/collection id of the tag/collection you want to delete, and  the content definition.

![](images/delete-tag-or-collection.png)

> 📘 Note
> 
> For more information about the API call used go to [Delete Tag or Collection](https://developer.nomad-cms.com/docs/delete-tag-or-collection)

## Add Related Content

For this example we are going to add the image in our movie as the related content for the video in our movie. First enter add related when prompted. Then enter the content id of the video of your movie when prompted for content id and the content id of the image of your movie when prompted for related id. Then enter asset for the content definition.

![](images/add-related-content.png)

> 📘 Note
> 
> For more information about the API call used go to [Add Related Content](https://developer.nomad-cms.com/docs/add-related-content)

## Delete Related Content

To delete the related content made in the example above, enter the content id of the movie when prompted for the content Id, the video id when prompted for the related Content Id, and asset for content definition.

![](images/delete-related-content.png)

> 📘 Note
> 
> For more information about the API call used go to [Delete Related Content](https://developer.nomad-cms.com/docs/delete-related-content)

## Bulk Update

To update metadata in bulk enter bulk. Then enter the id(s) of the content(s) you want to update. Then add the collection id(s), the related content id(s), and/or the tag id(s) you want to update.

![](images/bulk-update.png)

> 📘 Note
> 
> For more information about the API call used go to [Bulk Update Metadata](https://developer.nomad-cms.com/docs/bulk-update-metadata)

## Add Custom Properties

To add custom properties to a content enter add custom properties when prompted. Then enter the content id of the asset you want to add custom properties to, the name and date of the custom properties, the custom properties you want to add, and optionally, the available start and end date. The properties will show up under `customAttributes`.

![](images/add-custom-properties.png)

> 📘 Note
>
> For more information about the API call used go to [Add Custom Properties](https://developer.nomad-cms.com/docs/add-custom-properties)