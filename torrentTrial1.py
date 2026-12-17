import hashlib
import json
import os
from PIL import Image

file_path = r"C:\Users\talmid\Downloads\images.jpg"
filename = os.path.basename(file_path)

send_file_name = filename.replace(".", "_")

with open(file_path, "rb") as file:
    file_data = file.read()

#the general hash
file_hash = hashlib.sha256(file_data).hexdigest()
counter = 1
pieces_hashes = []
for i in range(0, len(file_data),1024):
    piece = file_data[i:i + 1024]
    piece_hash = hashlib.sha256(piece).hexdigest()
    pieces_hashes.append(piece_hash)
    with open(f"{send_file_name}_{counter}.tor", "wb") as f:
        f.write(piece)
    counter+=1

#JSON file
torrent_data = {
    "filename": filename,
    "ips": [],
    "piece_size": 1024,
    "num_of_pieces": len(pieces_hashes),
    "pieces": pieces_hashes,
    "file_hash": file_hash
}

torrent_filename = "torrent.json"

with open(torrent_filename, "w") as torrent_file:
    json.dump(torrent_data, torrent_file)


#----------part b---------

with open(torrent_filename, "r") as torrent_file:
    torrent_data = json.load(torrent_file)

piece_size = torrent_data["piece_size"]
expected_hashes = torrent_data["pieces"]
expected_file_hash = torrent_data["file_hash"]

counter = 1
restored_data = bytearray()
for i, expected_hash in enumerate(expected_hashes):
    #start = i * piece_size
    with open(f"{send_file_name}_{counter}.tor", "rb") as f:
        piece = f.read()
    counter += 1

    #piece = file_data[start:start + piece_size]
    actual_hash = hashlib.sha256(piece).hexdigest()
    if actual_hash != expected_hash:
        print("file doesnt match")
        break
    restored_data.extend(piece)
else:
    actual_file_hash = hashlib.sha256(restored_data).hexdigest()
    if actual_file_hash == expected_file_hash:
        restored_filename = filename
        with open(restored_filename, "wb") as restored_file:
            restored_file.write(restored_data)
            print("yay opened")
            img = Image.open(restored_filename)
            img.show()
    else:
        print("file doesnt match")
