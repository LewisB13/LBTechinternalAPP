# dropbox_utils.py
import dropbox

def upload_to_dropbox(access_token, file_path, dropbox_path):
    """Upload a file to Dropbox."""
    dbx = dropbox.Dropbox(access_token)
    with open(file_path, "rb") as f:
        dbx.files_upload(f.read(), dropbox_path, mode=dropbox.files.WriteMode.overwrite)
        print("File uploaded to Dropbox")
