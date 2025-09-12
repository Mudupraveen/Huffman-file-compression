from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import os
from algorithms.huffman import HuffmanCoding
import json
import time

app = Flask(__name__)
CORS(app)

# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMP_DIR = os.path.join(BASE_DIR, 'temp')

# Create temp directory if it doesn't exist
os.makedirs(TEMP_DIR, exist_ok=True)

# Initialize Huffman coding
huffman = HuffmanCoding()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/compress', methods=['POST'])
def compress():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Generate unique filename using timestamp
        timestamp = str(int(time.time()))
        input_path = os.path.join(TEMP_DIR, f'input_{timestamp}.txt')
        output_path = os.path.join(TEMP_DIR, f'compressed_{timestamp}.huf')
        
        # Save uploaded file temporarily
        file.save(input_path)
        
        # Compress the file
        compression_info = huffman.compress_file(input_path, output_path)
        
        # Read the compressed file content
        with open(output_path, 'r', encoding='utf-8') as f:
            compressed_data = json.load(f)
        
        # Clean up input file
        try:
            os.remove(input_path)
        except:
            pass
        
        return jsonify({
            'success': True,
            'compression_info': compression_info,
            'compressed_content': compressed_data['data'],
            'download_path': f'/download/{os.path.basename(output_path)}'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download/<filename>')
def download_file(filename):
    try:
        file_path = os.path.join(TEMP_DIR, filename)
        if not os.path.exists(file_path):
            return jsonify({'error': 'File not found'}), 404
            
        return send_file(
            file_path,
            as_attachment=True,
            download_name=filename
        )
    except Exception as e:
        return jsonify({'error': str(e)}), 404

@app.route('/decompress', methods=['POST'])
def decompress():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Generate unique filename using timestamp
        timestamp = str(int(time.time()))
        input_path = os.path.join(TEMP_DIR, f'input_{timestamp}.huf')
        output_path = os.path.join(TEMP_DIR, f'decompressed_{timestamp}.txt')
        
        file.save(input_path)
        
        # Decompress the file
        compression_info = huffman.decompress_file(input_path, output_path)
        
        # Read the decompressed content
        with open(output_path, 'r', encoding='utf-8') as f:
            decompressed_content = f.read()
        
        # Clean up temporary files
        try:
            os.remove(input_path)
            os.remove(output_path)
        except:
            pass
        
        return jsonify({
            'success': True,
            'compression_info': compression_info,
            'decompressed_content': decompressed_content
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Clean up old files periodically (files older than 1 hour)
def cleanup_old_files():
    current_time = time.time()
    for filename in os.listdir(TEMP_DIR):
        file_path = os.path.join(TEMP_DIR, filename)
        # Remove files older than 1 hour
        if os.path.isfile(file_path) and current_time - os.path.getmtime(file_path) > 3600:
            try:
                os.remove(file_path)
            except:
                pass

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True) 