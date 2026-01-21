import os
import uuid
from flask import Flask, request, jsonify, send_from_directory, render_template_string
from demo7 import render_multiplication  # 导入你的函数

app = Flask(__name__)
OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ===== 前端页面 =====
@app.route('/')
def index():
    return render_template_string('''
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>多位数乘法动画生成器</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 40px auto; padding: 20px; }
        input { padding: 8px; font-size: 16px; width: 120px; margin: 5px; }
        button { padding: 10px 20px; font-size: 16px; background: #4CAF50; color: white; border: none; cursor: pointer; }
        button:disabled { background: #cccccc; }
        .result { margin-top: 30px; }
        video { width: 100%; max-width: 700px; border: 1px solid #ddd; margin-top: 10px; }
        .loading { color: #e74c3c; }
    </style>
</head>
<body>
    <h2>🔢 多位数乘法动画生成器</h2>
    <p>输入两个整数，自动生成乘法竖式动画！</p>
    
    <form id="form">
        <input type="number" id="num1" value="123" min="1"> × 
        <input type="number" id="num2" value="45" min="1">
        <br><br>
        <label><input type="checkbox" id="high_quality"> 高质量（较慢）</label>
        <br><br>
        <button type="submit" id="btn">🎬 生成动画</button>
    </form>

    <div id="status" class="loading"></div>
    <div id="result" class="result"></div>

    <script>
        document.getElementById('form').onsubmit = async (e) => {
            e.preventDefault();
            const num1 = document.getElementById('num1').value;
            const num2 = document.getElementById('num2').value;
            const highQuality = document.getElementById('high_quality').checked;
            const btn = document.getElementById('btn');
            const status = document.getElementById('status');
            const result = document.getElementById('result');

            if (!num1 || !num2 || num1 <= 0 || num2 <= 0) {
                alert('请输入正整数！');
                return;
            }

            btn.disabled = true;
            status.textContent = '⏳ 正在渲染动画...（可能需要 10-60 秒）';
            result.innerHTML = '';

            try {
                const res = await fetch('/api/render', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ num1: parseInt(num1), num2: parseInt(num2), high_quality: highQuality })
                });

                const data = await res.json();
                if (res.ok) {
                    status.textContent = '✅ 渲染完成！';
                    result.innerHTML = `
                        <video controls>
                            <source src="${data.video_url}" type="video/mp4">
                            您的浏览器不支持视频播放。
                        </video>
                        <br>
                        <a href="${data.download_url}" download>📥 下载视频</a>
                    `;
                } else {
                    throw new Error(data.error || '未知错误');
                }
            } catch (err) {
                console.error(err);
                status.textContent = '❌ 错误: ' + err.message;
            } finally {
                btn.disabled = false;
            }
        };
    </script>
</body>
</html>
    ''')

# ===== API 接口 =====
@app.route('/api/render', methods=['POST'])
def api_render():
    try:
        data = request.get_json()
        num1 = int(data['num1'])
        num2 = int(data['num2'])
        high_quality = bool(data.get('high_quality', False))

        if num1 <= 0 or num2 <= 0:
            return jsonify({'error': '数字必须为正整数'}), 400
        if num1 > 99999 or num2 > 99999:
            return jsonify({'error': '数字过大，请小于 100000'}), 400

        # 渲染视频
        quality = "high_quality" if high_quality else "low_quality"
        video_path = render_multiplication(num1, num2, OUTPUT_DIR, quality)

        filename = os.path.basename(video_path)
        return jsonify({
            'video_url': f'/video/{filename}',
            'download_url': f'/download/{filename}'
        })

    except Exception as e:
        print("渲染错误:", str(e))
        return jsonify({'error': f'渲染失败: {str(e)}'}), 500

# ===== 提供视频文件 =====
@app.route('/video/<filename>')
def serve_video(filename):
    return send_from_directory(OUTPUT_DIR, filename)

@app.route('/download/<filename>')
def download_video(filename):
    return send_from_directory(OUTPUT_DIR, filename, as_attachment=True)

if __name__ == '__main__':
    print("🚀 服务启动中... 访问 http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=False)