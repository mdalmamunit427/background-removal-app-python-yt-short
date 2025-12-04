import os
from flask import Flask, render_template, request
from rembg import remove
from PIL import Image

app = Flask(__name__)

# Configure upload folder
UPLOAD_FOLDER = 'static/uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        if 'file' not in request.files:
            return 'No file uploaded'
        
        file = request.files['file']
        if file.filename == '':
            return 'No file selected'

        if file:
            # 1. Save the original file
            input_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(input_path)

            # 2. Process with rembg (AI Magic)
            input_image = Image.open(input_path)
            output_image = remove(input_image)

            # 3. Save the result
            output_filename = 'no_bg_' + file.filename
            output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
            output_image.save(output_path)

            # 4. Show the page with the result
            return render_template('index.html', 
                                   original_image=input_path, 
                                   result_image=output_path)

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)