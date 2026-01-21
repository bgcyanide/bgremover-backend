# app.py
from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
from rembg import remove
from PIL import Image
import io

app = Flask(__name__)

# CORS Enable - Taaki tumhari website se API call ho sake
CORS(app, origins=["*"])

@app.route('/')
def home():
    return jsonify({
        "status": "running",
        "message": "DesigMart Background Remover API"
    })

@app.route('/remove-bg', methods=['POST'])
def remove_background():
    try:
        # Check if image received
        if 'image' not in request.files:
            return jsonify({"error": "No image provided"}), 400
        
        file = request.files['image']
        
        # Read image
        input_image = Image.open(file.stream)
        
        # Remove background using rembg
        output_image = remove(input_image)
        
        # Convert to bytes
        img_byte_arr = io.BytesIO()
        output_image.save(img_byte_arr, format='PNG')
        img_byte_arr.seek(0)
        
        # Send back
        return send_file(
            img_byte_arr,
            mimetype='image/png',
            as_attachment=False
        )
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("🚀 DesigMart BG Remover API Running...")
    print("📍 URL: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)