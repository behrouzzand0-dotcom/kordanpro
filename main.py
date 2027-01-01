
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="Kordan Pro")

@app.get("/", response_class=HTMLResponse)
def dashboard():
    return """
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Kordan Pro</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#101827;color:#eaf0fa;font-family:Tahoma,Arial}
header{background:#182438;padding:22px;text-align:center;border-bottom:1px solid #304158}
h1{margin:0;color:#42d6b0;font-size:27px}
header p{color:#9aabc0;margin:10px 0 0}
main{max-width:1050px;margin:25px auto;padding:12px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:15px}
.card{background:#1b2a40;border:1px solid #30435d;border-radius:14px;padding:20px}
.card h3{font-size:14px;color:#aabbd0;margin:0 0 18px}
.value{font-size:34px;font-weight:bold}
.unit{font-size:15px;color:#9aabc0}
.green{color:#42d6b0}
.blue{color:#58a9ff}
.orange{color:#ffbd66}
.status{font-size:19px;font-weight:bold}
.section{margin:25px 0 14px;font-size:19px}
.chart{width:100%;height:145px;margin-top:8px}
.chart svg{width:100%;height:100%;overflow:visible}
.axis{stroke:#40536d;stroke-width:1}
.line1{fill:none;stroke:#42d6b0;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.line2{fill:none;stroke:#58a9ff;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
footer{text-align:center;color:#8193aa;padding:30px;font-size:12px}
</style>
</head>
<body>
<header>
<h1>KORDAN PRO</h1>
<p>Industrial Monitoring & Control System</p>
</header>
<main>
<div class="grid">
<div class="card">
<h3>دمای محیط</h3>
<div class="value green">26.5 <span class="unit">°C</span></div>
</div>
<div class="card">
<h3>رطوبت محیط</h3>
<div class="value blue">48 <span class="unit">%</span></div>
</div>
<div class="card">
<h3>وضعیت درب</h3>
<div class="status green">● بسته</div>
</div>
<div class="card">
<h3>وضعیت چراغ</h3>
<div class="status orange">● روشن</div>
</div>
<div class="card">
<h3>ارتباط دستگاه</h3>
<div class="status green">● آنلاین</div>
</div>
<div class="card">
<h3>وضعیت سرور</h3>
<div class="status green">● فعال</div>
</div>
</div>

<h2 class="section">نمودار تغییرات دما (۲۴ ساعت)</h2>
<div class="card">
<div class="chart">
<svg viewBox="0 0 600 140" preserveAspectRatio="none">
<path class="axis" d="M0 20H600 M0 65H600 M0 110H600"/>
<polyline class="line1" points="0,85 75,70 150,78 225,48 300,58 375,35 450,52 525,42 600,48"/>
</svg>
</div>
<div style="display:flex;justify-content:space-between;color:#9aabc0;font-size:11px">
<span>۰۰:۰۰</span><span>۰۶:۰۰</span><span>۱۲:۰۰</span><span>۱۸:۰۰</span><span>۲۴:۰۰</span>
</div>
</div>

<h2 class="section">نمودار تغییرات رطوبت (۲۴ ساعت)</h2>
<div class="card">
<div class="chart">
<svg viewBox="0 0 600 140" preserveAspectRatio="none">
<path class="axis" d="M0 20H600 M0 65H600 M0 110H600"/>
<polyline class="line2" points="0,75 75,82 150,60 225,70 300,45 375,55 450,38 525,50 600,42"/>
</svg>
</div>
<div style="display:flex;justify-content:space-between;color:#9aabc0;font-size:11px">
<span>۰۰:۰۰</span><span>۰۶:۰۰</span><span>۱۲:۰۰</span><span>۱۸:۰۰</span><span>۲۴:۰۰</span>
</div>
</div>
</main>
<footer>Kordan Pro | Industrial IoT Monitoring</footer>
</body>
</html>
"""

@app.get("/api/status")
def status():
    return {
        "server": "online",
        "temperature": 26.5,
        "humidity": 48,
        "door": "closed",
        "light": "on",
        "device": "online"
    }
