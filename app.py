from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
        <head>
            <title>Cloud-Native DevOps Project</title>
            <style>
                /* Soft pastel gradient background */
                body {
                    background: linear-gradient(135deg, #ffd6e0, #c6f0ff, #d9fcd9, #fff1b8);
                    background-size: 400% 400%;
                    animation: gradientBG 20s ease infinite;
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    margin: 0;
                    text-align: center;
                    padding-top: 100px;
                    color: #333;
                }

                @keyframes gradientBG {
                    0% { background-position: 0% 50%; }
                    50% { background-position: 100% 50%; }
                    100% { background-position: 0% 50%; }
                }

                .container {
                    background-color: rgba(255, 255, 255, 0.8);
                    display: inline-block;
                    padding: 60px 80px;
                    border-radius: 25px;
                    box-shadow: 0 8px 20px rgba(0,0,0,0.1);
                    animation: fadeIn 2s ease-in-out;
                }

                @keyframes fadeIn {
                    from { opacity: 0; transform: translateY(-20px); }
                    to { opacity: 1; transform: translateY(0); }
                }

                h1 {
                    font-size: 48px;
                    background: linear-gradient(to right, #ff6ea0, #6a5aff, #00d1ff);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                }

                p {
                    font-size: 22px;
                    margin-top: 20px;
                    color: #555;
                }

                .highlight {
                    font-weight: bold;
                    color: #f39c12;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Welcome to Cloud-Native DevOps Project!</h1>
                <p>This project demonstrates a <span class="highlight">CI/CD pipeline</span> using GitHub Actions.</p>
            </div>
        </body>
    </html>
    """

if __name__ == '__main__':
    app.run()
