import hashlib;
import json;


def calculate_hash(file_path):
    sha256 = hashlib.sha256();

    with open(file_path, "rb") as file:
        data = file.read()
        sha256.update(data);

    return sha256.hexdigest();


files = [
    "test_files/sample.txt",
    "test_files/sample2.txt"
];

baseline = {};

for file_path in files:
    file_hash = calculate_hash(file_path);
    baseline[file_path] = file_hash;


with open("baseline.json", "w") as json_file:
    json.dump(baseline, json_file, indent=4);

print("Baseline created successfully!");

print(json.dumps(baseline, indent=4));
