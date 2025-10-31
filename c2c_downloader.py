# Standard libs
import argparse
import json
# Internal libs
import downloader

if __name__ == "__main__":
    # Parse args
    parser = argparse.ArgumentParser(
        prog='c2c_downloader.py',
        description='This program download data from camptocamp'
    )
    parser.add_argument("-c", '--config-path', help='Path to the configuration file.')
    args = parser.parse_args()

    # Get parameters
    with open(args.config_path) as f:
        params = json.load(f)

    # Download
    c2c_downloader = downloader.C2CDownloader(params["doc_type"], params["data_directory"])
    c2c_downloader.load_doc_ids_from_uri(params["filters"], force=params["force"])
    c2c_downloader.download_docs()
