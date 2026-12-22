import json

x = {
    "angle": 20.0,
    "keypoints": [
        [100, 200],
        [40, 200],
    ]
}

with open("output/test.json", "w") as f:
    json.dump(x, f, indent=4)

print("OK")
