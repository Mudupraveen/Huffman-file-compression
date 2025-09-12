import heapq
from collections import defaultdict
from typing import Dict, List, Tuple, Union
import json

class HuffmanNode:
    def __init__(self, char: Union[str, bytes], freq: int):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq

class HuffmanCoding:
    def __init__(self):
        self.heap = []
        self.codes = {}
        self.reverse_mapping = {}
        self.compression_info = {}

    def make_frequency_dict(self, data: Union[str, bytes]) -> Dict[Union[str, bytes], int]:
        frequency = defaultdict(int)
        if isinstance(data, str):
            for char in data:
                frequency[char] += 1
        else:  
            for byte in data:
                frequency[byte] += 1
        return frequency

    def make_heap(self, frequency: Dict[Union[str, bytes], int]):
        for key, freq in frequency.items():
            node = HuffmanNode(key, freq)
            heapq.heappush(self.heap, node)

    def merge_nodes(self):
        while len(self.heap) > 1:
            node1 = heapq.heappop(self.heap)
            node2 = heapq.heappop(self.heap)

            merged = HuffmanNode(None, node1.freq + node2.freq)
            merged.left = node1
            merged.right = node2

            heapq.heappush(self.heap, merged)

    def make_codes_helper(self, root: HuffmanNode, current_code: str):
        if root is None:
            return

        if root.char is not None:
            self.codes[root.char] = current_code
            self.reverse_mapping[current_code] = root.char
            return

        self.make_codes_helper(root.left, current_code + "0")
        self.make_codes_helper(root.right, current_code + "1")

    def make_codes(self):
        root = heapq.heappop(self.heap)
        current_code = ""
        self.make_codes_helper(root, current_code)

    def get_encoded_text(self, data: Union[str, bytes]) -> str:
        encoded_text = ""
        if isinstance(data, str):
            for char in data:
                encoded_text += self.codes[char]
        else:  
            for byte in data:
                encoded_text += self.codes[byte]
        return encoded_text

    def pad_encoded_text(self, encoded_text: str) -> str:
        extra_padding = 8 - len(encoded_text) % 8
        for i in range(extra_padding):
            encoded_text += "0"
        #starting padding becuase of errors while decompressing
        padded_info = "{0:08b}".format(extra_padding)
        encoded_text = padded_info + encoded_text
        return encoded_text

    def get_byte_array(self, padded_encoded_text: str) -> bytearray:
        if len(padded_encoded_text) % 8 != 0:
            print("Encoded text not padded properly")
            exit(0)
        
        b = bytearray()
        for i in range(0, len(padded_encoded_text), 8):
            byte = padded_encoded_text[i:i+8]
            b.append(int(byte, 2))
        return b

    def compress(self, data: Union[str, bytes]) -> Tuple[str, Dict]:
        self.heap = []
        self.codes = {}
        self.reverse_mapping = {}
        self.compression_info = {}
        frequency = self.make_frequency_dict(data)
        self.compression_info['frequencies'] = dict(frequency)
        self.make_heap(frequency)
        self.merge_nodes()
        self.make_codes()
        self.compression_info['huffman_codes'] = dict(self.codes)

        # Encode the data
        encoded_text = self.get_encoded_text(data)
        padded_encoded_text = self.pad_encoded_text(encoded_text)
        b = self.get_byte_array(padded_encoded_text)
        
        # Calculate compression statistics
        original_bits = len(data) * 8
        compressed_bits = len(b) * 8
        self.compression_info['original_bits'] = original_bits
        self.compression_info['compressed_bits'] = compressed_bits
        self.compression_info['compression_ratio'] = (original_bits - compressed_bits) / original_bits * 100

        return padded_encoded_text, self.reverse_mapping

    def get_compression_info(self) -> Dict:
        return self.compression_info

    def compress_file(self, input_path: str, output_path: str) -> Dict:
        with open(input_path, 'rb') as file:
            data = file.read()
            try:
                # Try to decode as text
                text_data = data.decode('utf-8')
                compressed_data, reverse_mapping = self.compress(text_data)
            except UnicodeDecodeError:
                # If not text, compress as binary
                compressed_data, reverse_mapping = self.compress(data)

        # Create a readable JSON structure
        compressed_info = {
            'mapping': {str(k): v for k, v in reverse_mapping.items()},
            'data': compressed_data,
            'info': self.compression_info
        }

        # Save in a readable format
        with open(output_path, 'w', encoding='utf-8') as file:
            json.dump(compressed_info, file, indent=2)

        return self.compression_info

    def decompress(self, compressed_data: str, reverse_mapping: Dict) -> Union[str, bytes]:
        # First 8 bits contain the padding information
        padding_info = compressed_data[:8]
        extra_padding = int(padding_info, 2)
        
        # Remove padding info and extra padding from compressed data
        encoded_text = compressed_data[8:-extra_padding] if extra_padding > 0 else compressed_data[8:]
        
        current_code = ""
        decoded_data = []
        is_binary = isinstance(next(iter(reverse_mapping.values())), bytes)

        for bit in encoded_text:
            current_code += bit
            if current_code in reverse_mapping:
                decoded_data.append(reverse_mapping[current_code])
                current_code = ""

        if is_binary:
            return b''.join(decoded_data)
        return ''.join(decoded_data)

    def decompress_file(self, input_path: str, output_path: str) -> Dict:
        with open(input_path, 'r', encoding='utf-8') as file:
            compressed_info = json.load(file)
            compressed_data = compressed_info['data']
            reverse_mapping = {k: v for k, v in compressed_info['mapping'].items()}
            self.compression_info = compressed_info.get('info', {})

        decompressed_data = self.decompress(compressed_data, reverse_mapping)

        with open(output_path, 'wb') as file:
            if isinstance(decompressed_data, str):
                file.write(decompressed_data.encode('utf-8'))
            else:
                file.write(decompressed_data)

        return self.compression_info 