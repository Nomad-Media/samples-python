from nomad_media_pip.src.nomad_sdk import Nomad_SDK
from config import config
import json

nomad_sdk = Nomad_SDK(config)

def search():
    search_results = nomad_sdk.search(None, None, None, 
        [  
            {
                "fieldName": "contentDefinitionId",  
                "operator": "Equals",  
                "values": "eb710e28-7c44-492e-91f9-8acd0cd9331c"  
            },  
            {  
                "fieldName": "languageId",  
                "operator": "Equals",  
                "values": "c66131cd-27fc-4f83-9b89-b57575ac0ed8"  
            }  
        ], None, 
        [  
            {  
                "name": "contentDefinitionId"  
            },  
            {  
                "name": "contentDefinitionTitle"  
            },  
            {  
                "name": "plot"  
            },  
            {  
                "name": "releaseDate"  
            },  
            {  
                "name": "genre"  
            },  
            {  
                "name": "image",  
                "SearchResultFields": [  
                    {  
                        "name": "fullUrl"  
                    }  
                ]  
            },  
      	    {  
                "name": "movieFile",  
                "SearchResultFields": [  
                    {  
                        "name": "fullUrl"  
                    }  
                ]  
            }  
        ])

    # Loop through items and display each title
    print("items:")
    for item in search_results['items']:
        print(item['id'] + " - " + item['title'])

    # Loop through related items and display each title
    print("related items:")
    for item in search_results['relatedItems']:
        print(item['id'] + " - " + item['title'] + " - " + item['identifiers'].get('tipperId', 'None'))

if __name__ == "__main__":
    search()
    