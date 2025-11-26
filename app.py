from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
      current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
      return f'''
      <h1>欢迎使用Flask！这是我用Claude Code创建的第一个应用</h1>
      <p>当前时间：{current_time}</p>
      <hr>
      <p><a href="/about">关于页面</a> | <a href="/info">个人信息</a> | <a href="/hello/张三">示例：你好张三</a></p>
      '''

@app.route('/about')
def about():
      return '''
      <h1>关于本项目</h1>
      <p>这是一个学习项目，用于掌握Claude Code和Flask开发</p>
      <hr>
      <p><a href="/">返回主页</a></p>
      '''

@app.route('/info')
def info():
      return '''
      <h1>个人信息</h1>
      <p><strong>名字：</strong>张三</p>
      <p><strong>学习目标：</strong>掌握Flask框架开发，学习使用Claude Code进行高效编程</p>
      <hr>
      <p><a href="/">返回主页</a></p>
      '''

@app.route('/hello/<name>')
def hello(name):
      return f'''
      <h1>你好，{name}！</h1>
      <p>欢迎访问我的Flask应用</p>
      <hr>
      <p><a href="/">返回主页</a></p>
      '''

if __name__ == '__main__':
      app.run(debug=True)