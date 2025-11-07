from flask import Flask, request, render_template, send_file, jsonify
from werkzeug.exceptions import RequestEntityTooLarge
import os
from werkzeug.utils import secure_filename
import tempfile
import uuid

# 检查pdf2docx是否可用
try:
    from pdf2docx import Converter
    PDF2DOCX_AVAILABLE = True
except ImportError as e:
    PDF2DOCX_AVAILABLE = False
    print(f"警告: pdf2docx库未安装: {e}")
    print("请运行: pip install pdf2docx")

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 限制上传文件大小为50MB
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'outputs'

# 确保上传和输出文件夹存在
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

# 错误处理器：确保所有错误都返回JSON格式
@app.errorhandler(RequestEntityTooLarge)
def handle_file_too_large(e):
    return jsonify({'error': '文件大小超过限制（最大50MB）'}), 413

@app.errorhandler(404)
def handle_not_found(e):
    if request.path.startswith('/upload') or request.path.startswith('/download'):
        return jsonify({'error': '请求的资源不存在'}), 404
    return e

@app.errorhandler(500)
def handle_internal_error(e):
    if request.path.startswith('/upload') or request.path.startswith('/download'):
        return jsonify({'error': '服务器内部错误'}), 500
    return e

@app.errorhandler(Exception)
def handle_exception(e):
    # 捕获所有未处理的异常，确保返回JSON
    import traceback
    error_trace = traceback.format_exc()
    print(f"Unhandled Error: {str(e)}")
    print(error_trace)
    
    # 对于API端点，始终返回JSON
    if request.path.startswith('/upload') or request.path.startswith('/download') or request.path.startswith('/health'):
        return jsonify({
            'error': f'服务器错误: {str(e)}',
            'type': type(e).__name__
        }), 500
    
    # 对于其他路径，如果是调试模式，返回详细错误
    if app.debug:
        raise e
    else:
        raise e

ALLOWED_EXTENSIONS = {'pdf'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# 添加请求前处理，确保所有API请求都返回JSON
@app.before_request
def before_request():
    # 设置JSON响应的Content-Type
    if request.path.startswith('/upload') or request.path.startswith('/download') or request.path.startswith('/health'):
        pass  # 这些端点已经会返回JSON

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/health')
def health_check():
    """健康检查端点"""
    return jsonify({
        'status': 'ok',
        'pdf2docx_available': PDF2DOCX_AVAILABLE
    })

@app.route('/upload', methods=['POST'])
def upload_file():
    pdf_path = None
    docx_path = None
    
    try:
        if 'file' not in request.files:
            return jsonify({'error': '没有文件被上传'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': '没有选择文件'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': '只支持PDF格式文件'}), 400
        
        # 检查pdf2docx是否可用
        if not PDF2DOCX_AVAILABLE:
            return jsonify({'error': 'PDF转换库未安装，请运行: pip install pdf2docx'}), 500
        
        # 生成唯一文件名
        unique_id = str(uuid.uuid4())
        pdf_filename = secure_filename(file.filename)
        pdf_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{unique_id}_{pdf_filename}")
        docx_filename = os.path.splitext(pdf_filename)[0] + '.docx'
        docx_path = os.path.join(app.config['OUTPUT_FOLDER'], f"{unique_id}_{docx_filename}")
        
        # 保存上传的PDF文件
        file.save(pdf_path)
        
        # 转换PDF到Word
        try:
            cv = Converter(pdf_path)
            cv.convert(docx_path)
            cv.close()
        except Exception as conv_error:
            raise Exception(f'PDF转换失败: {str(conv_error)}')
        
        # 检查转换后的文件是否存在
        if not os.path.exists(docx_path):
            raise Exception('转换后的文件未生成')
        
        # 删除临时PDF文件
        if os.path.exists(pdf_path):
            os.remove(pdf_path)
        
        return jsonify({
            'success': True,
            'download_url': f'/download/{unique_id}_{docx_filename}',
            'filename': docx_filename
        })
    
    except Exception as e:
        # 清理可能存在的临时文件
        if pdf_path and os.path.exists(pdf_path):
            try:
                os.remove(pdf_path)
            except:
                pass
        if docx_path and os.path.exists(docx_path):
            try:
                os.remove(docx_path)
            except:
                pass
        
        import traceback
        error_detail = str(e)
        print(f"Upload error: {error_detail}")
        print(traceback.format_exc())
        
        return jsonify({'error': f'转换失败: {error_detail}'}), 500

@app.route('/download/<filename>')
def download_file(filename):
    file_path = os.path.join(app.config['OUTPUT_FOLDER'], filename)
    
    if not os.path.exists(file_path):
        return jsonify({'error': '文件不存在'}), 404
    
    return send_file(
        file_path,
        as_attachment=True,
        download_name=filename,
        mimetype='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
    )

if __name__ == '__main__':
    # 启动前检查依赖
    if not PDF2DOCX_AVAILABLE:
        print("\n" + "="*50)
        print("警告: pdf2docx库未安装!")
        print("请运行以下命令安装:")
        print("  pip install pdf2docx")
        print("="*50 + "\n")
    
    # 从环境变量获取端口，生产环境使用
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'
    
    print("启动Flask服务器...")
    print(f"PDF转换库状态: {'可用' if PDF2DOCX_AVAILABLE else '不可用'}")
    print(f"端口: {port}")
    print(f"调试模式: {debug}")
    print("健康检查: http://localhost:{}/health".format(port))
    
    app.run(debug=debug, host='0.0.0.0', port=port)

