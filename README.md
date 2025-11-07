# PDF转Word转换器

一个简单易用的Web应用，可以将PDF文件转换为Word格式（.docx）。

## 功能特点

- ✅ 支持PDF文件上传（最大50MB）
- ✅ 拖拽上传功能
- ✅ 实时转换进度显示
- ✅ 自动下载转换后的Word文件
- ✅ 现代化、响应式UI设计
- ✅ 文件自动清理，保护隐私

## 安装步骤

### 1. 安装Python依赖

```bash
pip install -r requirements.txt
```

### 2. 运行应用

```bash
python app.py
```

### 3. 访问应用

在浏览器中打开：`http://localhost:5000`

## 使用方法

1. 点击上传区域或拖拽PDF文件到页面上
2. 选择要转换的PDF文件
3. 点击"开始转换"按钮
4. 等待转换完成
5. 点击"下载Word文件"按钮下载转换后的文件

## 技术栈

- **后端**: Flask (Python)
- **转换库**: pdf2docx
- **前端**: HTML5, CSS3, JavaScript (原生)

## 故障排除

### 问题：服务器返回HTML错误页面

如果遇到"服务器返回了HTML错误页面"的错误，请按以下步骤检查：

1. **检查依赖是否安装**
   ```bash
   pip install -r requirements.txt
   ```

2. **检查服务器是否正常运行**
   - 确保在终端看到 "Running on http://0.0.0.0:5000" 消息
   - 访问 `http://localhost:5000/health` 检查服务器状态

3. **查看服务器终端输出**
   - 查看是否有Python错误或异常信息
   - 检查是否有 "pdf2docx库未安装" 的警告

4. **测试服务器连接**
   ```bash
   python test_server.py
   ```

5. **检查浏览器控制台**
   - 按F12打开开发者工具
   - 查看Console标签中的错误信息
   - 查看Network标签中请求的详细信息

### 问题：PDF转换库未安装

如果看到 "PDF转换库未安装" 的错误：
```bash
pip install pdf2docx
```

### 问题：端口被占用

如果5000端口被占用，可以修改 `app.py` 最后一行的端口号：
```python
app.run(debug=True, host='0.0.0.0', port=8080)  # 改为其他端口
```

## 注意事项

- 转换质量取决于PDF文件的复杂程度
- 包含大量图片或复杂布局的PDF可能转换效果不理想
- 转换后的文件会自动保存在`outputs`文件夹中
- 上传的文件会在转换后自动删除
- 确保已安装所有依赖：`pip install -r requirements.txt`

## 健康检查

访问 `http://localhost:5000/health` 可以检查服务器状态和依赖是否安装。

## 文件结构

```
pdf/
├── app.py              # Flask主应用
├── templates/
│   └── index.html      # 前端页面
├── uploads/            # 临时上传文件夹（自动创建）
├── outputs/            # 输出文件夹（自动创建）
├── requirements.txt    # Python依赖
├── test_server.py      # 服务器测试脚本
└── README.md          # 说明文档
```

## 部署说明

⚠️ **重要**: GitHub Pages 只能托管静态网站，**不支持Flask等后端应用**。如果您看到404错误，这是因为GitHub Pages无法运行Python后端。

### 推荐的免费部署平台

#### 方案1: Render.com (推荐)

1. 访问 [Render.com](https://render.com) 并注册账号
2. 点击 "New +" → "Web Service"
3. 连接您的GitHub仓库
4. 配置信息：
   - **Name**: pdf2word
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python app.py`
5. 点击 "Create Web Service"
6. 等待部署完成（约5-10分钟）

#### 方案2: Railway.app

1. 访问 [Railway.app](https://railway.app) 并注册
2. 点击 "New Project" → "Deploy from GitHub repo"
3. 选择您的仓库
4. Railway会自动检测Python项目并部署
5. 可能需要添加环境变量 `PORT=5000`

#### 方案3: PythonAnywhere

1. 访问 [PythonAnywhere](https://www.pythonanywhere.com) 注册免费账号
2. 上传项目文件
3. 在Web标签页配置WSGI文件
4. 设置静态文件路径

#### 方案4: Vercel (需要修改)

Vercel支持Python，但需要特殊配置。可以创建 `vercel.json` 配置文件。

### 本地运行

如果您只想在本地运行：

```bash
# 安装依赖
pip install -r requirements.txt

# 运行应用
python app.py

# 访问 http://localhost:5000
```

### 环境变量

生产环境可以通过环境变量配置：

- `PORT`: 服务器端口（默认: 5000）
- `FLASK_DEBUG`: 调试模式（默认: True）

## 许可证

MIT License

