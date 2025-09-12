# Huffman Coding Visualizer

A web-based application that demonstrates Huffman coding compression algorithm with an interactive user interface. Built with Flask and featuring a modern, responsive design.

## 📋 Description

This project implements the Huffman coding algorithm, a lossless data compression technique that uses variable-length codes for different characters based on their frequency of occurrence. The application provides both compression and decompression functionality through an intuitive web interface.

## ✨ Features

- **File Compression**: Upload text files and compress them using Huffman coding
- **File Decompression**: Decompress previously compressed files back to original text
- **Visual Statistics**: View compression ratios, file sizes, and character frequencies
- **Huffman Code Table**: See the generated Huffman codes for each character
- **Download Support**: Download compressed files for later use
- **Modern UI**: Clean, responsive design with Bootstrap and custom CSS
- **Real-time Processing**: Fast compression and decompression with progress indicators

## 🛠️ Technologies Used

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Algorithm**: Huffman Coding Implementation
- **Dependencies**: Flask, Flask-CORS

## 📁 Project Structure

```
DAA/
├── src/
│   ├── algorithms/
│   │   └── huffman.py          # Huffman coding implementation
│   ├── templates/
│   │   └── index.html          # Web interface
│   ├── temp/                   # Temporary file storage
│   └── web_app.py              # Flask application
├── sample_text.txt             # Sample text file for testing
├── sample_text_1.txt           # Additional sample text
└── venv/                       # Virtual environment
```

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd DAA
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install flask flask-cors
   ```

4. **Run the application**
   ```bash
   cd src
   python web_app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:5000` to access the application

## 📖 Usage

1. **Compress a File**:
   - Click "Choose File" and select a text file
   - Click "Compress" to compress the file
   - View compression statistics and download the compressed file

2. **Decompress a File**:
   - Click "Choose File" and select a `.huf` compressed file
   - Click "Decompress" to restore the original content
   - View the decompressed text and statistics

## 🔧 How It Works

### Huffman Coding Algorithm

1. **Frequency Analysis**: Count the frequency of each character in the input
2. **Tree Construction**: Build a binary tree based on character frequencies
3. **Code Generation**: Assign shorter codes to more frequent characters
4. **Encoding**: Replace characters with their corresponding Huffman codes
5. **Compression**: Store the encoded data along with the code mapping

### Key Components

- **HuffmanNode**: Represents nodes in the Huffman tree
- **HuffmanCoding**: Main class implementing the compression algorithm
- **Web Interface**: Flask routes for file upload, compression, and decompression
- **Temporary Storage**: Handles file uploads and temporary storage

## 📊 Compression Statistics

The application displays:
- Original file size (in bits)
- Compressed file size (in bits)
- Compression ratio (percentage saved)
- Character frequency table
- Generated Huffman codes

## 🧪 Testing

Use the provided sample text files (`sample_text.txt` and `sample_text_1.txt`) to test the compression and decompression functionality.

## 📝 Notes

- The application automatically cleans up temporary files after 1 hour
- Supports both text and binary file compression
- Compressed files are stored in JSON format for readability
- The web interface is fully responsive and works on mobile devices

## OUTPUT
![Alt text](https://drive.google.com/file/d/1wyCncuz9t_vTACZB_OuIuLnnvtOqMnmP/view?usp=sharing)
