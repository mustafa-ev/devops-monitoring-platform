import os
import json
from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>DevOps Sistem İzleme Dashboard</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 30px; background-color: #f4f4f9; }
        h1 { color: #333; }
        .card { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); margin-bottom: 20px; }
        pre { background: #272822; color: #f8f8f2; padding: 15px; border-radius: 5px; overflow-x: auto; }
    </style>
</head>
<body>
    <h1>DevOps Canlı Sistem & Port Raporu</h1>
    
    <div class="card">
        <h2>Sistem Envanter Raporu</h2>
        <pre>{{ envanter_data }}</pre>
    </div>

    <div class="card">
        <h2>Port Kontrol Raporu</h2>
        <pre>{{ port_data }}</pre>
    </div>
</body>
</html>
"""

def json_oku(dosya_yolu):
    try:
        if os.path.exists(dosya_yolu):
            with open(dosya_yolu, 'r', encoding='utf-8') as f:
                return json.dumps(json.load(f), indent=4, ensure_ascii=False)
        return "Rapor henüz oluşturulmadı."
    except Exception as e:
        return f"Dosya okunurken hata oluştu: {str(e)}"

@app.route('/')
def home():
    envanter = json_oku('/data/envanter/sistem_raporu.json')
    port = json_oku('/data/port/port_raporu.json')
    return render_template_string(HTML_TEMPLATE, envanter_data=envanter, port_data=port)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)