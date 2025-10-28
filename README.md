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