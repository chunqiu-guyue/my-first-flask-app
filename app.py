"""
我的第一个Flask Web服务器
作者：fangchunqiu
日期：2026-02
"""

from flask import Flask

app=Flask(__name__)

@app.route('/')
def hello_world():
    """首页，返回Hello World"""
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>我的第一个Flask服务器</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                text-align: center;
                padding: 50px;
                background-color: #f0f0f0;
            }
            .container {
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 0 10px rgba(0,0,0,0.1);
                max-width: 600px;
                margin: 0 auto;
            }
            h1 {
                color: #333;
            }
            .message {
                background: #4CAF50;
                color: white;
                padding: 15px;
                border-radius: 5px;
                font-size: 24px;
                margin: 20px 0;
            }
            .info {
                background: #2196F3;
                color: white;
                padding: 10px;
                border-radius: 5px;
                margin: 10px 0;
            }
            a {
                display: inline-block;
                margin: 10px;
                padding: 10px 20px;
                background: #FF9800;
                color: white;
                text-decoration: none;
                border-radius: 5px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🎉 Flask Hello World 服务器</h1>
            <div class="message">Hello World! 你好，世界！</div>

            <div class="info">
                <p>这是我的第一个Web服务器</p>
                <p>服务器正在运行...</p>
            </div>

            <h2>测试链接：</h2>
            <p>
                <a href="/">首页</a>
                <a href="/hello/张三">个性化问候</a>
                <a href="/time">查看时间</a>
                <a href="/about">关于</a>
            </p>

            <div style="margin-top: 30px; color: #666; font-size: 14px;">
                <p>技术栈：Python + Flask</p>
                <p>版本：1.0.0</p>
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/hello/<name>')
def hello_name(name):
    """个性化问候页面"""
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>问候 - {name}</title>
        <style>
            body {{ font-family: Arial; text-align: center; padding: 50px; }}
            h1 {{ color: #333; }}
        </style>
    </head>
    <body>
        <h1>👋 你好，{name}！</h1>
        <p>欢迎访问我的Flask服务器</p>
        <p><a href="/">返回首页</a></p>
    </body>
    </html>
    '''

@app.route('/time')
def show_time():
    """显示当前时间"""
    from datetime import datetime

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>当前时间</title>
        <style>
            body {{ font-family: Arial; text-align: center; padding: 50px; }}
            .time {{ 
                font-size: 24px; 
                color: #2196F3; 
                font-weight: bold;
                margin: 20px;
            }}
        </style>
    </head>
    <body>
        <h1>🕒 当前服务器时间</h1>
        <div class="time">{current_time}</div>
        <p><a href="/">返回首页</a></p>
    </body>
    </html>
    '''

@app.route('/about')
def about():
    """关于页面"""
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>关于这个项目</title>
        <style>
            body { font-family: Arial; padding: 30px; max-width: 800px; margin: 0 auto; }
            h1 { color: #333; border-bottom: 2px solid #4CAF50; padding-bottom: 10px; }
            .section { background: #f9f9f9; padding: 20px; margin: 20px 0; border-radius: 5px; }
        </style>
    </head>
    <body>
        <h1>📖 关于这个项目</h1>

        <div class="section">
            <h2>项目介绍</h2>
            <p>这是我的第一个Flask Web服务器项目，用于学习后端开发基础。</p>
            <p>项目功能包括：首页展示、个性化问候、时间显示等。</p>
        </div>

        <div class="section">
            <h2>技术栈</h2>
            <ul>
                <li>Python 3.x</li>
                <li>Flask 框架</li>
                <li>HTML + CSS</li>
            </ul>
        </div>

        <div class="section">
            <h2>学习目标</h2>
            <p>✓ 学会搭建Web服务器</p>
            <p>✓ 理解HTTP请求/响应</p>
            <p>✓ 掌握基本的路由设计</p>
            <p>✓ 学习使用Git进行版本控制</p>
        </div>

        <p><a href="/">返回首页</a></p>
    </body>
    </html>
    '''

if __name__ == '__main__':
    print("=" * 60)
    print("🚀 Flask服务器启动中...")
    print("=" * 60)
    print("访问地址:")
    print("1. http://localhost:5000")
    print("2. http://127.0.0.1:5000")
    print("")
    print("📋 可用路由:")
    print("  /              - 首页")
    print("  /hello/<名字>  - 个性化问候")
    print("  /time          - 显示当前时间")
    print("  /about         - 关于页面")
    print("")
    print("🛑 按 Ctrl + C 停止服务器")
    print("=" * 60)

    app.run(debug=True, host='0.0.0.0', port=5000)
