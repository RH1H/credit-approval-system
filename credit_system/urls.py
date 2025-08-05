from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Credit Approval System</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                margin: 0;
                padding: 0;
                background: linear-gradient(135deg, #4facfe, #00f2fe);
                color: #333;
                text-align: center;
            }
            header {
                background: #003366;
                color: white;
                padding: 20px;
                font-size: 24px;
                font-weight: bold;
            }
            .container {
                margin: 50px auto;
                width: 60%;
                background: white;
                padding: 30px;
                border-radius: 15px;
                box-shadow: 0 4px 15px rgba(0,0,0,0.2);
            }
            h1 {
                color: #003366;
                margin-bottom: 20px;
            }
            ul {
                list-style: none;
                padding: 0;
            }
            li {
                margin: 15px 0;
            }
            a {
                display: inline-block;
                text-decoration: none;
                background: #007bff;
                color: white;
                padding: 12px 20px;
                border-radius: 8px;
                font-size: 16px;
                transition: 0.3s;
            }
            a:hover {
                background: #0056b3;
            }
            footer {
                margin-top: 30px;
                padding: 10px;
                font-size: 14px;
                color: #eee;
                background: #003366;
            }
        </style>
    </head>
    <body>
        <header>💳 Credit Approval System</header>
        <div class="container">
            <h1>Welcome to Your Bank Dashboard 🚀</h1>
            <p>Select a service to continue:</p>
            <ul>
                <li><a href="/admin/">🔑 Admin Panel</a></li>
                <li><a href="/api/register">🧑 Register Customer</a></li>
                <li><a href="/api/check-eligibility">📊 Check Eligibility</a></li>
                <li><a href="/api/create-loan">💰 Create Loan</a></li>
                <li><a href="/api/view-loan/1">📄 View Loan (example loan_id=1)</a></li>
                <li><a href="/api/view-loans/1">📂 View Customer Loans (example customer_id=1)</a></li>
            </ul>
        </div>
        <footer>© 2025 Credit Approval System | Powered by Django</footer>
    </body>
    </html>
    """
    return HttpResponse(html)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),   # Homepage with styled links
    path('api/', include('api.urls')),
]
