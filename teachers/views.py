from django.shortcuts import render

from django.http import HttpResponse
# Create your views here.


def teachers(request):
    html = """
    <!DOCTYPE html>
    <html lang="uz">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>O'qituvchilar</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body {
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                min-height: 100vh;
                text-align: center;
                padding: 50px 20px;
            }
            nav a { color: white; margin: 0 18px; text-decoration: none; font-size: 1.1rem; font-weight: 600; }
            nav a:hover { text-decoration: underline; }
            h1 { font-size: 3rem; margin: 40px 0 20px; }
            .content {
                max-width: 900px;
                margin: 0 auto;
                background: rgba(255,255,255,0.15);
                padding: 40px;
                border-radius: 20px;
            }
        </style>
    </head>
    <body>
        <nav>
            <a href="/">Bosh Sahifa</a>
            <a href="/students/">Talabalar</a>
            <a href="/teachers/">O'qituvchilar</a>
            <a href="/sciences/">Fanlar</a>
        </nav>
        <div class="content">
            <h1>👨‍🏫 O'qituvchilar Bo'limi</h1>
            <p style="font-size: 1.3rem;">O'qituvchilar ro'yxati, dars jadvali va boshqa ma'lumotlar shu yerda bo'ladi.</p>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)