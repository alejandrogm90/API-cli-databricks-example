import os
import sys
import requests

from dotenv import load_dotenv

load_dotenv()


def get_file_name(file_path: str) -> str:
    return file_path.split('/')[-1]

if __name__ == '__main__':
    """
    Example: pipenv run python load_file.py workspace/default/volume1/csv/indices ~/bolsa/archivo_local.csv
    """
    DATABRICKS_HOST = os.getenv("DATABRICKS_HOST", "")
    DATABRICKS_TOKEN = os.getenv("DATABRICKS_TOKEN", "")

    if DATABRICKS_HOST == "" or DATABRICKS_TOKEN == "":
        print("Valid environment variables must exist:")
        print(f"DATABRICKS_HOST={DATABRICKS_HOST}\nDATABRICKS_TOKEN={DATABRICKS_TOKEN}")
        exit(1)

    if len(sys.argv) < 3:
        exit(2)

    VOLUME_PATH = sys.argv[1]
    current_file = sys.argv[2]

    files = {'file': open(current_file, 'rb')}
    headers = {'Authorization': f'Bearer {DATABRICKS_TOKEN}'}

    file_name = get_file_name(current_file)
    destination=f"{DATABRICKS_HOST}/api/2.0/fs/files/Volumes/{VOLUME_PATH}/{file_name}"
    print(destination)
    response = requests.put(
        destination,
        headers=headers,
        data=files['file']
    )

    print(response.text)
