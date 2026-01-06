import argparse
import requests


def download_file(url, local_filename):
    if local_filename is None:
        local_filename = url.split("/")[-1]

    # Download file in streaming mode
    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        with open(local_filename, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)

    return local_filename


parser = argparse.ArgumentParser(description="CLI tool to download a file")

# command-line arguments
parser.add_argument("url", help="URL of the file to download")
parser.add_argument(
    "-o", "--output",
    help="Name to save the file locally",
    default=None
)

# parse arguments
args = parser.parse_args()

# execute
filename = download_file(args.url, args.output)
print(f"Downloaded successfully as: {filename}")
