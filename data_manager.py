import requests
import os
import role_promet
import patterns


def download_github_directory(api_url, local_path):
    # Important: We use the api_url passed as an argument to allow recursion
    # Instead of hardcoding the root URL inside the function.

    print(f"Fetching: {api_url}")
    response = requests.get(api_url)

    if response.status_code == 200:
        contents = response.json()

        # Ensure the local directory exists
        if not os.path.exists(local_path):
            os.makedirs(local_path)

        for item in contents:
            item_name = item['name']

            if item['type'] == 'file':
                file_url = item['download_url']
                print(f"  Downloading file: {item_name}")
                file_data = requests.get(file_url).content
                with open(os.path.join(local_path, item_name), 'wb') as f:
                    f.write(file_data)

            elif item['type'] == 'dir':
                # Recursive call for subdirectories
                new_api_url = item['url']
                new_local_path = os.path.join(local_path, item_name)
                print(f"Entering directory: {item_name}...")
                download_github_directory(new_api_url, new_local_path)

        print(f"Finished processing: {local_path}")
    else:
        print(f"Failed to fetch {api_url}. Status code: {response.status_code}")

# Usage
if __name__ == "__main__":
    # The starting point (API format)
    ROOT_URL = "https://api.github.com/repos/Walid-khaled/Design-Patterns-Detection-ML/contents/Dp_data"
    DESTINATION = "./data/Dp_data"

    print(f"Starting download to {DESTINATION}...")
    download_github_directory(ROOT_URL, DESTINATION)
# Usage

