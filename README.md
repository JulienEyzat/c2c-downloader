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