
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="Kordan Pro")

@app.get("/", response_class=HTMLResponse)
def dashboard():
    return r"""
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Kordan Pro | Smart Monitoring</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#0b1220;color:#edf3ff;font-family:Tahoma,Arial}
header{padding:22px 5%;background:#111c30;border-bottom:1px solid #263954}
.head{display:flex;justify-content:space-between;align-items:center;gap:15px;flex-wrap:wrap}
.logo{font-size:26px;font-weight:bold;color:#39dfb1;letter-spacing:1px}
.sub{font-size:12px;color:#8298b6;margin-top:8px}
.online{background:#123d36;color:#4cf0bd;padding:10px 15px;border-radius:30px;font-size:12px}
main{max-width:1200px;margin:28px auto;padding:0 18px}
h2{font-size:18px;margin:28px 0 16px}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:17px}
.card{background:linear-gradient(145deg,#17263d,#111c30);border:1px solid #293d59;border-radius:18px;padding:20px;box-shadow:0 12px 30px #0002}
.card-title{font-size:14px;color:#a9bbd5;margin-bottom:12px}
.gauge{width:100%;max-width:260px;display:block;margin:auto}
.gauge text{font-family:Tahoma,Arial;fill:#fff;text-anchor:middle}
.gauge .number{font-size:34px;font-weight:bold}
.gauge .unit{font-size:13px;fill:#a7b9d0}
.gauge .caption{font-size:12px;fill:#a7b9d0}
.meta{display:flex;justify-content:space-between;color:#91a5c1;font-size:12px;margin-top:4px}
.status{display:flex;align-items:center;gap:9px;font-size:14px}
.dot{width:10px;height:10px;border-radius:50%;display:inline-block}
.green{background:#35dfad;box-shadow:0 0 12px #35dfad}
.yellow{background:#ffbd59;box-shadow:0 0 12px #ffbd59}
.blue{background:#58a9ff}
.visual{height:190px;overflow:hidden;border-radius:13px;background:#1d3046;position:relative}
.visual svg{width:100%;height:100%;display:block}
.visual-label{display:flex;justify-content:space-between;align-items:center;margin-top:15px}
.visual-label strong{font-size:17px}
.tag{font-size:11px;border-radius:20px;padding:7px 12px;background:#153b35;color:#52e9bd}
.chart{width:100%;height:150px;display:block}
.chart text{fill:#91a5c1;font-size:10px}
.chart .gridline{stroke:#334761;stroke-width:1}
.chart .temp{fill:none;stroke:#ff9d57;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.chart .hum{fill:none;stroke:#58a9ff;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.footer{text-align:center;color:#607692;font-size:11px;padding:35px}
@media(max-width:650px){.grid{grid-template-columns:1fr}header{padding:18px}.card{padding:16px}}
</style>
</head>
<body>
<header>
 <div class="head">
  <div>
   <div class="logo">KORDAN PRO</div>
   <div class="sub">SMART PROPERTY & INDUSTRIAL MONITORING</div>
  </div>
  <div class="online">● SYSTEM ONLINE &nbsp; | &nbsp; DEMO</div>
 </div>
</header>
<main>
 <h2>نمای کلی وضعیت محیط</h2>
 <div class="grid">

  <section class="card">
   <div class="card-title">دمای محیط | TEMPERATURE</div>
   <svg class="gauge" viewBox="0 0 240 160">
    <defs>
     <linearGradient id="tg">
      <stop offset="0%" stop-color="#39d9ad"/>
      <stop offset="55%" stop-color="#ffc45d"/>
      <stop offset="100%" stop-color="#ff625f"/>
     </linearGradient>
    </defs>
    <path d="M30 125 A90 90 0 0 1 210 125" fill="none" stroke="#2b3b52" stroke-width="17" stroke-linecap="round"/>
    <path d="M30 125 A90 90 0 0 1 174 50" fill="none" stroke="url(#tg)" stroke-width="17" stroke-linecap="round"/>
    <text x="120" y="94" class="number">26.5</text>
    <text x="120" y="115" class="unit">°C</text>
    <text x="120" y="145" class="caption">NORMAL</text>
   </svg>
   <div class="meta"><span>0°C</span><span>دمای فعلی</span><span>50°C</span></div>
  </section>

  <section class="card">
   <div class="card-title">رطوبت محیط | HUMIDITY</div>
   <svg class="gauge" viewBox="0 0 240 160">
    <defs>
     <linearGradient id="hg">
      <stop offset="0%" stop-color="#3b82f6"/>
      <stop offset="100%" stop-color="#45e1df"/>
     </linearGradient>
    </defs>
    <path d="M30 125 A90 90 0 0 1 210 125" fill="none" stroke="#2b3b52" stroke-width="17" stroke-linecap="round"/>
    <path d="M30 125 A90 90 0 0 1 117 35" fill="none" stroke="url(#hg)" stroke-width="17" stroke-linecap="round"/>
    <text x="120" y="94" class="number">48</text>
    <text x="120" y="115" class="unit">%</text>
    <text x="120" y="145" class="caption">NORMAL</text>
   </svg>
   <div class="meta"><span>0%</span><span>رطوبت فعلی</span><span>100%</span></div>
  </section>

  <section class="card">
   <div class="card-title">روشنایی محوطه | LIGHTING</div>
   <div class="visual">
    <svg viewBox="0 0 400 190" preserveAspectRatio="xMidYMid slice">
     <defs>
      <linearGradient id="night" x2="0" y2="1">
       <stop stop-color="#192a49"/><stop offset="1" stop-color="#536078"/>
      </linearGradient>
      <radialGradient id="glow">
       <stop stop-color="#ffe7a0" stop-opacity=".9"/>
       <stop offset="1" stop-color="#ffc65b" stop-opacity="0"/>
      </radialGradient>
     </defs>
     <rect width="400" height="190" fill="url(#night)"/>
     <circle cx="320" cy="40" r="70" fill="url(#glow)"/>
     <path d="M0 145 Q120 115 230 145 T400 130 V190 H0" fill="#253d35"/>
     <path d="M270 120 V65 H282 V120" fill="#26313b"/>
     <path d="M262 65 Q276 42 290 65 Z" fill="#ffc95c"/>
     <circle cx="276" cy="78" r="48" fill="url(#glow)"/>
     <path d="M30 160 Q80 115 115 160 M105 155 Q160 110 190 160" fill="#365942"/>
     <path d="M0 175 H400" stroke="#819071" stroke-width="4"/>
     <text x="18" y="28" fill="white" font-size="13">OUTDOOR LIGHT</text>
    </svg>
   </div>
   <div class="visual-label">
    <strong>چراغ محوطه</strong>
    <span class="tag">روشن ●</span>
   </div>
   <div class="meta"><span>وضعیت آزمایشی رله</span><span>ON</span></div>
  </section>

  <section class="card">
   <div class="card-title">درب ورودی باغ | GATE STATUS</div>
   <div class="visual">
    <svg viewBox="0 0 400 190" preserveAspectRatio="xMidYMid slice">
     <defs>
      <linearGradient id="sky" y2="1">
       <stop stop-color="#77a8c4"/><stop offset="1" stop-color="#d2d9c3"/>
      </linearGradient>
      <linearGradient id="gate" x2="1">
       <stop stop-color="#172a30"/><stop offset=".5" stop-color="#486052"/><stop offset="1" stop-color="#182c30"/>
      </linearGradient>
     </defs>
     <rect width="400" height="190" fill="url(#sky)"/>
     <circle cx="325" cy="40" r="24" fill="#ffe9ae"/>
     <path d="M0 120 Q80 70 150 120 Q240 55 400 120 V190 H0" fill="#466c4c"/>
     <path d="M0 150 L400 135 V190 H0" fill="#84775e"/>
     <rect x="35" y="55" width="45" height="115" fill="#a99b7e"/>
     <rect x="320" y="55" width="45" height="115" fill="#a99b7e"/>
     <path d="M35 55 L57 30 L80 55 M320 55 L342 30 L365 55" fill="#6c6250"/>
     <rect x="81" y="78" width="239" height="91" fill="url(#gate)" stroke="#d0b985" stroke-width="3"/>
     <path d="M101 82 V166 M126 82 V166 M151 82 V166 M176 82 V166 M201 82 V166 M226 82 V166 M251 82 V166 M276 82 V166 M301 82 V166" stroke="#b3a37b" stroke-width="3"/>
     <path d="M85 105 H316 M85 143 H316" stroke="#b3a37b" stroke-width="3"/>
     <path d="M0 170 L400 170" stroke="#d6c59c" stroke-width="4"/>
     <text x="15" y="22" fill="#fff" font-size="13">GARDEN ENTRANCE</text>
    </svg>
   </div>
   <div class="visual-label">
    <strong>درب ورودی باغ</strong>
    <span class="tag">بسته ●</span>
   </div>
   <div class="meta"><span>سنسور MC-38</span><span>SECURE</span></div>
  </section>
 </div>

 <h2>نمودارهای عملکرد | 24H HISTORY</h2>
 <div class="grid">
  <section class="card">
   <div class="card-title">روند تغییرات دما</div>
   <svg class="chart" viewBox="0 0 400 150">
    <path class="gridline" d="M25 20H390 M25 55H390 M25 90H390 M25 125H390"/>
    <path class="temp" d="M25 95 Q60 85 90 90 T160 60 T230 72 T300 40 T390 52"/>
    <text x="25" y="145">۰۰</text><text x="110" y="145">۰۶</text><text x="200" y="145">۱۲</text><text x="290" y="145">۱۸</text><text x="370" y="145">۲۴</text>
   </svg>
  </section>
  <section class="card">
   <div class="card-title">روند تغییرات رطوبت</div>
   <svg class="chart" viewBox="0 0 400 150">
    <path class="gridline" d="M25 20H390 M25 55H390 M25 90H390 M25 125H390"/>
    <path class="hum" d="M25 75 Q60 80 90 65 T160 80 T230 48 T300 60 T390 42"/>
    <text x="25" y="145">۰۰</text><text x="110" y="145">۰۶</text><text x="200" y="145">۱۲</text><text x="290" y="145">۱۸</text><text x="370" y="145">۲۴</text>
   </svg>
  </section>
 </div>

 <h2>وضعیت ارتباطات</h2>
 <div class="card">
  <div class="status"><span class="dot green"></span> سرور Render فعال</div>
  <hr style="border-color:#30435a;margin:17px 0">
  <div class="status"><span class="dot yellow"></span> ESP8266 ـ حالت نمایشی</div>
  <hr style="border-color:#30435a;margin:17px 0">
  <div class="status"><span class="dot green"></span> سیستم مانیتورینگ آماده توسعه</div>
 </div>
</main>
<div class="footer">KORDAN PRO • SMART MONITORING SYSTEM • DEMO VERSION</div>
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
        "device": "demo"
    }
