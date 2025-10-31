# Standard libs
import json
import os
import urllib.parse
# External libs
import requests
import tqdm

class C2CDownloader:
    """
    This class provides functions to download data from camptocamp.org.
    The downloaded data are put as json files in the data directory.
    It cannot download the forum content yet.

    Parameters:
        - doc_type (str): The type of document to download from c2c. One of : 
            - outings
            - routes
            - waypoints
            - images
            - books
            - articles
            - areas
            - xreports
        - data_directory (str): Path to the directory containing the data.
    """

    def __init__(self, doc_type, data_directory):
        # Init variables
        self.camptocamp_base_api_uri = "https://api.camptocamp.org"
        self.data_directory = data_directory
        self.doc_type = doc_type
        self.doc_directory = os.path.join(self.data_directory, self.doc_type)
        # Init folders
        if not os.path.isdir(self.data_directory):
            os.mkdir(self.data_directory)
        if not os.path.isdir(self.doc_directory):
            os.mkdir(self.doc_directory)

    def __get_docs_uri(self, base_url, doc_type, filters):
        """
        Format the uri to get the list of docs

        Parameters:
            - base_url: Camptocamp base url
            - doc_type: The doc type as defined before
            - filters: A dict containing the filters
        """
        filters["limit"] = 100
        filters["offset"] = "{i}"
        filters_list = [f"{filter_key}={filter_value}" for filter_key, filter_value in filters.items()]
        filters_str = "&".join(filters_list)
        docs_uri = f"{base_url}/{doc_type}?{filters_str}"
        return docs_uri

    def __get_number_of_docs(self, docs_uri):
        r = requests.get(docs_uri.format(i=0))
        rjson = r.json()
        total_doc = rjson["total"]
        return total_doc

    def load_doc_ids_from_uri(self, filters, force=False):
        """
        Get a list of c2c document ids from filters.

        Parameters:
            - filters (dict): Dictionnary of filters to apply to download documents
              Example of filters:
                {
                    "qa": "medium,great",
                    "bbox": "390416,5357563,1072016,5974599"
                    "act": "snow_ice_mixed"
                    "date": "2017-01-01,2024-12-31"
                }
            - force (bool): Force to download again already downloaded files

        Returns:
            doc_ids (list): List containing the document ids to download
        """
        # Set docs uri
        docs_uri = self.__get_docs_uri(self.camptocamp_base_api_uri, self.doc_type, filters)

        # Get the number of docs
        total_doc = self.__get_number_of_docs(docs_uri)
        print(f"Number of docs to download : {total_doc}")

        # Get the already downloaded ids
        downloaded_ids = set([os.path.splitext(file_name)[0] for file_name in os.listdir(self.doc_directory)])

        # Get all doc ids
        doc_ids = []
        for i in tqdm.tqdm(range(0, total_doc+1, 100)):
            r = requests.get(docs_uri.format(i=i))
            rjson = r.json()
            for doc in rjson["documents"]:
                if force or str(doc["document_id"]) not in downloaded_ids:
                    doc_ids.append(doc["document_id"])

        self.doc_ids = doc_ids

    def download_docs(self):
        """
        Downloads the document ids and put them in the data directory
        """
        for doc_id in tqdm.tqdm(self.doc_ids):
            output_file_path = os.path.join(self.doc_directory, f"{doc_id}.json")
            doc_uri = f"{self.camptocamp_base_api_uri}/{self.doc_type}/{doc_id}?cook=fr"
            r = requests.get(doc_uri)
            rjson = r.json()
            with open(output_file_path, 'w') as f:
                json.dump(rjson, f)
