from flask import Flask, render_template, request, jsonify
from difflib import unified_diff, context_diff, SequenceMatcher
import os
import tempfile

app = Flask(__name__)

def read_file_content(file):
    """Read file content, handling different encodings."""
    encodings = ['utf-8', 'latin-1', 'cp1252']
    for encoding in encodings:
        try:
            file.seek(0)
            content = file.read()
            if isinstance(content, bytes):
                return content.decode(encoding)
            return content
        except (UnicodeDecodeError, AttributeError):
            continue
    # If all text encodings fail, read as binary
    try:
        file.seek(0)
        content = file.read()
        if isinstance(content, bytes):
            return content.decode('utf-8', errors='replace')
        return content
    except Exception as e:
        return f"Error reading file: {str(e)}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/compare', methods=['POST'])
def compare():
    try:
        if 'file1' not in request.files or 'file2' not in request.files:
            return jsonify({'error': 'Please upload both files'}), 400
        
        file1 = request.files['file1']
        file2 = request.files['file2']
        mode = request.form.get('mode', 'unified')
        
        if file1.filename == '' or file2.filename == '':
            return jsonify({'error': 'Please select both files'}), 400
        
        file1_content = read_file_content(file1)
        file2_content = read_file_content(file2)
        
        file1_lines = file1_content.splitlines(keepends=True)
        file2_lines = file2_content.splitlines(keepends=True)
        
        result = {
            'file1_name': file1.filename,
            'file2_name': file2.filename,
            'identical': file1_content == file2_content
        }
        
        if mode == 'unified':
            diff = list(unified_diff(
                file1_lines,
                file2_lines,
                fromfile=file1.filename,
                tofile=file2.filename,
                lineterm=''
            ))
            result['diff'] = diff
            result['diff_text'] = ''.join(diff)
            
        elif mode == 'context':
            diff = list(context_diff(
                file1_lines,
                file2_lines,
                fromfile=file1.filename,
                tofile=file2.filename,
                lineterm=''
            ))
            result['diff'] = diff
            result['diff_text'] = ''.join(diff)
            
        elif mode == 'side_by_side':
            result['file1_content'] = file1_content
            result['file2_content'] = file2_content
            result['file1_lines'] = file1_lines
            result['file2_lines'] = file2_lines
            
            # Calculate differences for highlighting
            matcher = SequenceMatcher(None, file1_lines, file2_lines)
            differences = []
            for tag, i1, i2, j1, j2 in matcher.get_opcodes():
                differences.append({
                    'tag': tag,
                    'file1_start': i1,
                    'file1_end': i2,
                    'file2_start': j1,
                    'file2_end': j2
                })
            result['differences'] = differences
        
        # Count differences
        if mode in ['unified', 'context']:
            num_diffs = len([line for line in result['diff'] 
                           if line.startswith(('+', '-')) 
                           and not line.startswith(('+++', '---'))])
            result['num_differences'] = num_diffs
        else:
            num_diffs = sum(1 for d in result['differences'] 
                          if d['tag'] in ['replace', 'delete', 'insert'])
            result['num_differences'] = num_diffs
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
