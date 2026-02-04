import os
import json
import cv2
import numpy as np


def detect(data_directory: str):
    with open(os.path.join(data_directory, "config.json"), "r") as file:
        data = json.load(file)

    image = cv2.imread("temp/test.jpg")
    for row in data["spots"]:
        for spot in row:
            cropped = image[spot[0] : spot[2], spot[1] : spot[3]]
            is_occupied = check_spot_is_occupied(cropped, data["threshold"])
            print(is_occupied)


def check_spot_is_occupied(image, threshold):
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)

    value_threshold = threshold["value"]
    saturation_threshold = threshold["saturation"]

    value_count = np.count_nonzero(v > value_threshold)
    saturation_count = np.count_nonzero(s > saturation_threshold)

    value_percent = value_count / v.size
    saturation_percent = saturation_count / h.size

    return value_percent > 0.5 or saturation_percent > 0.5
