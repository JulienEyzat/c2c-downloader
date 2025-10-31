# Usage

Example :

```python
import downloader

# Set parameters
doc_type = "outings"
data_directory = "data"
filters = {
    "qa": "medium,great",
    "bbox": "390416,5357563,1072016,5974599",
    "act": "snow_ice_mixed",
    "date": "2024-01-01,2024-12-31"
}

# Download
c2c_downloader = downloader.C2CDownloader(doc_type, data_directory)
c2c_downloader.load_doc_ids_from_uri(filters)
c2c_downloader.download_docs()
```

# INSTALLATION

First, you need to install python.

Then, install the librairies from the requierements.txt file. For example with pip :

    pip install -r requirements.txt

# USAGE

Example usage :

    python c2c_downloader.py -c config_example.json

Options
- -c: The path to the configuration file.

Configuration file options
- doc_type: The type of documents to download from camptocamp. One of:
    - outings
    - routes
    - waypoints
    - images
    - books
    - articles
    - areas
    - xreports
- data_directory: Path to the directory containing the data
- filters: Filters to apply to download documents. See `config_example.json` for an example.
- force: Force to download again already downloaded files