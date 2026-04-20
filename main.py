from flask import Flask, render_template_string
import os

app = Flask(__name__)

# Get environment variable
APP_NAME = os.environ.get('APP_NAME', 'Tugas PaaS - Default')
DEBUG_MODE = os.environ.get('DEBUG_MODE', 'false')

@app.route('/')
def home():
    html_template = '''
    <!DOCTYPE html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{{ app_name }}</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 20px;
            }
            .container {
                background: white;
                border-radius: 10px;
                box-shadow: 0 10px 40px rgba(0,0,0,0.3);
                padding: 40px;
                max-width: 600px;
                text-align: center;
            }
            h1 {
                color: #667eea;
                margin-bottom: 20px;
                font-size: 2.5em;
            }
            .env-info {
                background: #f5f7fa;
                border-left: 4px solid #667eea;
                padding: 20px;
                margin: 20px 0;
                text-align: left;
                border-radius: 5px;
            }
            .env-info h3 {
                color: #333;
                margin-bottom: 10px;
            }
            .env-var {
                margin: 10px 0;
                font-family: 'Courier New', monospace;
                color: #555;
                background: white;
                padding: 10px;
                border-radius: 3px;
                border: 1px solid #ddd;
            }
            .label {
                font-weight: bold;
                color: #667eea;
            }
            .status {
                display: inline-block;
                padding: 10px 20px;
                background: #4CAF50;
                color: white;
                border-radius: 20px;
                margin: 10px 0;
                font-weight: bold;
            }
            .footer {
                margin-top: 30px;
                color: #999;
                font-size: 0.9em;
            }
            .badge {
                display: inline-block;
                padding: 5px 15px;
                background: #667eea;
                color: white;
                border-radius: 20px;
                font-size: 0.9em;
                margin: 5px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 {{ app_name }}</h1>
            
            <div class="status">✓ Aplikasi Berjalan Normal</div>
            
            <div class="env-info">
                <h3>📋 Environment Variables</h3>
                <div class="env-var">
                    <span class="label">APP_NAME:</span><br>
                    {{ app_name }}
                </div>
                <div class="env-var">
                    <span class="label">DEBUG_MODE:</span><br>
                    {{ debug_mode }}
                </div>
            </div>
            
            <div class="env-info">
                <h3>ℹ️ Informasi Platform</h3>
                <div class="env-var">
                    <span class="label">Platform:</span><br>
                    Google App Engine (Python 3.11)
                </div>
                <div class="env-var">
                    <span class="label">Service:</span><br>
                    Platform as a Service (PaaS)
                </div>
            </div>
            
            <div>
                <span class="badge">PaaS</span>
                <span class="badge">Google Cloud</span>
                <span class="badge">Cloud Native</span>
            </div>
            
            <div class="footer">
                <p>Tugas 6: Deployment Aplikasi Web Managed</p>
                <p>JTI Polinema - Teknologi Informasi</p>
            </div>
        </div>
    </body>
    </html>
    '''
    return render_template_string(html_template, 
                                  app_name=APP_NAME,
                                  debug_mode=DEBUG_MODE)

@app.route('/health')
def health():
    return {'status': 'healthy'}, 200

@app.route('/api/env')
def get_env():
    return {
        'APP_NAME': APP_NAME,
        'DEBUG_MODE': DEBUG_MODE,
        'ENVIRONMENT': 'production'
    }, 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=DEBUG_MODE.lower() == 'true')
