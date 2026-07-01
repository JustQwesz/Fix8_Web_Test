from flask import Flask, render_template
from pathlib import Path
import json
import os
from PIL import Image

app = Flask(__name__)

def generate_circle_json():
    
    #get data
    with open("static/datasets/0008_00_01.json", 'r') as f:
        data = json.load(f)

    #find width and height of image
    with Image.open("static/datasets/CNDA002.png") as img:
        width, height = img.size

    output_json = []
    for list in data["fixations"]:
        temp_dic = {}
        temp_dic["x_pct"] = list[0] / width
        temp_dic["y_pct"] = list[1] / height
        temp_dic["radius"] = list[2] / 33
        temp_dic["color"] = "rgba(255, 0, 0, 0.4)"
        temp_dic["bordercolor"] = "rgba(255, 0, 0, 0.8)"
        output_json.append(temp_dic)

    with open("circles.json", "w") as json_file:
        json.dump(output_json, json_file, indent=4)

@app.route('/')
def index():

    generate_circle_json()

    json_path = os.path.join(app.root_path, 'circles.json')
    
    # Load the JSON data safely
    try:
        with open(json_path, 'r') as file:
            circles_data = json.load(file)
    except FileNotFoundError:
        # Fallback default values if the file goes missing
        circles_data = []

    return render_template("index.html", circles_data=circles_data)

if __name__ == "__main__":
    app.run(debug=True)