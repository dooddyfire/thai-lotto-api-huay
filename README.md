<div align="center">

<a href="https://supapongai.com/lottery-api/">
  <img src="assets/hero-sweetiess.png" alt="SupapongAI Lotto Results API — ผลหวยครบ จบใน API เดียว พร้อม SweetieSS" width="100%" />
</a>

# API ผลหวยรัฐบาล หวยฮานอย หวยลาว หวยยี่กี และหวยหุ้น

**หวยรัฐบาล · ฮานอย · ลาว · ยี่กี · หวยหุ้น · ไทยเย็น · ผลย้อนหลัง · ปฏิทิน · เลขเด็ด**

<a href="https://app.supapongai.com/docs/lotto/index.html"><img src="assets/open-manual.svg" width="246" height="50" alt="เปิดคู่มือและทดลอง API ทั้ง 5 หมวด" /></a>
<a href="https://app.supapongai.com/docs/lotto/Lotto-API-Manual.docx"><img src="assets/download-docx.svg" width="230" height="50" alt="ดาวน์โหลดคู่มือ DOCX" /></a>

[AI Skill](skills/lotto-api/SKILL.md) · [ราคาและติดต่อ](https://app.supapongai.com/docs/lotto/index.html#contact)

**SweetieSS Lottery Results API** รวมคู่มือดึงผลหวยหลายหมวดด้วย JSON สำหรับเว็บไซต์ แอป และบอต: หวยรัฐบาลไทย หวยฮานอย หวยลาว หวยยี่กี (ยีกี่) หวยหุ้น และหวยไทยเย็น พร้อมตัวอย่าง Python, Node.js และ cURL รวมถึง API scrape หวยรัฐบาลฟรีแบบรันเอง

[หวยฮานอย](#hanoi-api) · [หวยลาว](#laos-api) · [หวยยี่กี](#yeekee-api) · [หวยหุ้น](#stock-api) · [หวยไทยเย็น](#thaiyen-api) · [หวยรวม](#all-lottery-api)


[![REST API](https://img.shields.io/badge/REST-API-9874B5?style=for-the-badge)](https://supapongai.com/lottery-api/)
[![JSON](https://img.shields.io/badge/RESPONSE-JSON-B89ACD?style=for-the-badge)](#response-example)
[![Free scraper](https://img.shields.io/badge/FREE-GOVERNMENT_SCRAPER-C59A35?style=for-the-badge)](#free-government-api)

<br/>

<a href="https://supapongai.com/ผลหวย/"><img src="assets/view-results-v2.svg" height="43" alt="ดูผลหวย" width="180" /></a>&nbsp;
<a href="https://supapongai.com/lottery-api/"><img src="assets/signup-api-key-v2.svg" height="43" alt="สมัครใช้ API KEY" width="180" /></a>&nbsp;
<a href="#free-government-api"><img src="assets/free-api-v2.svg" height="43" alt="เริ่มใช้ API ฟรี" width="180" /></a>

<br/><br/>

<code>https://api.supapongai.com/api/v1</code>　🔑 <code>X-API-KEY · lotto</code>

</div>

## 💜 SweetieSS API — เริ่มเชื่อมต่อในหน้าเดียว

ส่วนนี้เป็นบริการที่ใช้ API Key ส่วน scraper หวยรัฐบาลฟรีมีคำสั่งติดตั้งแยกอยู่ [ด้านล่าง](#free-government-api)

<table>
<tr>
<td width="48%" valign="top">
<h3>🗂️ Endpoints</h3>
<p><code>GET /lotto/huay</code><br/>หวยรวม</p>
<p><code>GET /lotto/huay?type=hanoi</code><br/>หวยฮานอย</p>
<p><code>GET /lotto/huay?type=laos</code><br/>หวยลาว</p>
<p><code>GET /lotto</code><br/>หวยรัฐบาล</p>
<p><code>GET /lotto/yeekee</code><br/>หวยยี่กี</p>
<p><code>GET /lotto/stock</code><br/>หวยหุ้น</p>
<p><code>GET /lotto/thaiyen</code><br/>หวยไทยเย็น</p>
<p><code>GET /lotto/history/types</code><br/>รหัสค่ายย้อนหลัง</p>
<p><code>GET /lotto/history</code><br/>ผลหวยย้อนหลัง</p>
<p><code>GET /lotto/schedule?year=2569</code><br/>ปฏิทินหวยรัฐบาล</p>
<p><code>GET /lotto/lucky-numbers</code><br/>เลขเด็ดจากข่าว</p>
</td>
<td width="52%" valign="top">
<h3>🐍 Python</h3>
<pre lang="python">import os
import requests

base = "https://api.supapongai.com/api/v1"
response = requests.get(
    f"{base}/lotto/huay",
    params={"type": "hanoi"},
    headers={
        "X-API-KEY": os.environ["LOTTO_API_KEY"]
    },
    timeout=30,
)
response.raise_for_status()
print(response.json())</pre>
<h3>✨ JSON ตัวอย่าง</h3>
<pre lang="json">{
  "success": true,
  "total": 1,
  "data": [{
    "nameTh": "ฮานอยเช้า",
    "type": "hanoi",
    "top3": "617",
    "bottom2": "98",
    "time": "08:30",
    "stale": false
  }]
}</pre>
<p>ข้อมูลจำลอง ไม่ใช่ผลล่าสุด</p>
</td>
</tr>
</table>

> **ℹ️ HTTP status:** `403` ตรวจ API Key · `429` เกินโควตา · `503` บริการยังไม่พร้อม

<a id="results-preview"></a>
## ✨ ตัวอย่างหน้าผลหวย

ภาพตัวอย่างรูปแบบการแสดงผลที่ผู้จัดทำให้มา **เป็นภาพนิ่ง ไม่ใช่ผลหวยสด** วันที่และเลขในภาพไม่ได้อัปเดตอัตโนมัติ กดภาพเพื่อเปิดหน้าผลหวยบนเว็บไซต์และตรวจวันที่ของแต่ละงวด

<a href="https://supapongai.com/ผลหวย/">
  <img src="assets/lottery-results-preview.png" alt="ภาพตัวอย่างหน้าผลหวย SupapongAI โทนทองและม่วง แสดงการ์ดหวยรัฐบาล ธกส ออมสิน ไทยเย็น และฮานอย — ไม่ใช่ข้อมูลสด" width="100%" />
</a>

<div align="center">

**[🌷 เปิดหน้าผลหวย](https://supapongai.com/ผลหวย/)　·　[💜 ดูรายละเอียด Lottery API](https://supapongai.com/lottery-api/)**

</div>

---

## ผลหวยและ Lottery API สำหรับนักพัฒนา

Repository นี้รวมคู่มือเชื่อมต่อ **API ผลหวย (Thai Lottery API / Lotto API)** ของ SweetieSS API Portal พร้อมตัวอย่างเรียกข้อมูล JSON เพื่อนำไปแสดงบนเว็บไซต์ แอปพลิเคชัน ระบบแจ้งเตือน หรือบอต รองรับตัวอย่างการดึงหวยรัฐบาลไทย หวยฮานอย หวยลาว หวยยี่กี หวยหุ้น และหวยไทยเย็นตามเอกสารที่ได้รับ

มีสองส่วนให้เลือก: **Free Government Lottery API** เป็น server สำหรับ scrape หวยรัฐบาลที่รันเองได้โดยไม่ใช้คีย์ และ **SweetieSS API** เป็นตัวอย่าง client เชื่อมบริการหลายหมวดด้วยคีย์ `lotto` ส่วนฟรีไม่ได้รวมฐานข้อมูลย้อนหลังหรือ source code ของบริการ SweetieSS

> **อยากดูผลหวยอย่างเดียว?** เปิด [หน้าผลหวย SupapongAI](https://supapongai.com/ผลหวย/) ได้เลย ส่วนหน้านี้เหมาะสำหรับคนที่ต้องการเขียนโค้ดเชื่อมต่อข้อมูล

### เริ่มตรงไหนดี?

- [🎁 API หวยรัฐบาลฟรี ไม่ต้องใช้คีย์](#free-government-api)
- [เริ่มใช้ SweetieSS API](#quick-start)
- [Endpoint ที่รองรับ](#endpoints)
- [ตัวอย่าง JSON และฟิลด์ข้อมูล](#response-example)
- [การจัดการข้อผิดพลาด](#errors)
- [คำถามที่พบบ่อย](#faq)
- [English overview](#english-overview)

<a id="free-government-api"></a>
## 🎁 API หวยรัฐบาลฟรี — Free Thai Lottery API

เริ่มทดลองทำเว็บผลหวยได้ด้วย **Python scraper + JSON API ที่รันเอง** ดึงข้อมูลจากหน้าเว็บ Sanook โดยไม่ใช้ API Key ของ SweetieSS คำว่า “ฟรี” หมายถึงไม่มีค่าคีย์สำหรับโค้ดส่วนนี้ หากนำขึ้นโฮสต์อาจมีค่าใช้จ่ายของโฮสต์ และยังไม่มี public endpoint ฟรีที่โครงการเปิดให้เรียก

### เปิด API ในเครื่อง

ใช้ Python 3.10 ขึ้นไป จากโฟลเดอร์ repository:

```bash
python -m pip install -r requirements-free.txt
python -m free_api.server
```

เปิดอีก terminal แล้วเรียก:

```bash
# งวดล่าสุดที่พบผลหลักครบในหน้าต้นทาง
curl --fail http://127.0.0.1:8080/latest

# ระบุงวด: วันเดือนปี พ.ศ. แบบ DDMMBBBB
curl --fail http://127.0.0.1:8080/lotto/16112569
```

### ได้ข้อมูลอะไรบ้าง?

- `first`: รางวัลที่ 1
- `front_three`: เลขหน้า 3 ตัว สองรางวัล
- `back_three`: เลขท้าย 3 ตัว สองรางวัล
- `back_two`: เลขท้าย 2 ตัว
- `draw_date`, `source`, `fetched_at`, `cached`: วันที่งวด ต้นทาง เวลาดึงข้อมูล และสถานะแคช

เก็บเลขเป็น string เพื่อรักษาเลขศูนย์นำหน้า เช่น `"06"` ส่วนฟรียังไม่คืนรางวัลข้างเคียงและรางวัลที่ 2–5

**ลองดึงจากเว็บจริงแล้ววันที่ 30 พฤศจิกายน 2026:** เลือกงวด 16 พฤศจิกายน 2569 และอ่านผลหลักครบ พร้อมผ่าน automated tests สำหรับการแยกผล แคช และกรณีต้นทางผิดพลาด การทดสอบนี้ไม่ได้รับประกันว่าหน้าเว็บต้นทางจะไม่เปลี่ยนในอนาคต

[📖 คู่มือ Free API และตัวอย่าง JSON](docs/free-government-api.md) · [🐍 Source code](free_api/server.py)

### อยากต่อผลหวยหลายหมวด?

ส่วนฟรีเหมาะสำหรับเริ่มเชื่อมหวยรัฐบาล หากต้องการฮานอย ลาว ยี่กี หวยหุ้น และไทยเย็น ดู [บริการ SweetieSS Lottery API](https://supapongai.com/lottery-api/) และตัวอย่างด้านล่าง โดย endpoint และรูปแบบ JSON ของสองส่วนนี้ต่างกัน

<a id="quick-start"></a>
## 🚀 เริ่มใช้งาน SweetieSS API ผลหวย

### 1. เตรียม API Key

ดูรายละเอียดการสมัครและเงื่อนไขปัจจุบันที่ [Lottery API](https://supapongai.com/lottery-api/) แล้วใช้ API Key หมวด **lotto** ส่งใน header `X-API-KEY` ทุกคำขอ

```text
Base URL: https://api.supapongai.com/api/v1
Header:   X-API-KEY: YOUR_API_KEY
```

ตั้งค่า environment variable ใน terminal บน macOS / Linux:

```bash
export LOTTO_API_KEY='YOUR_API_KEY'
```

PowerShell:

```powershell
$env:LOTTO_API_KEY = 'YOUR_API_KEY'
```

เก็บคีย์ไว้ฝั่ง server หรือ environment ของระบบ หลีกเลี่ยงการใส่คีย์จริงลง GitHub หรือ JavaScript ที่ส่งให้ browser

### 2. ทดลองด้วย cURL

```bash
curl --fail-with-body --max-time 30 \
  'https://api.supapongai.com/api/v1/lotto/huay?type=hanoi' \
  -H "X-API-KEY: $LOTTO_API_KEY"
```

### 3. ดึงผลหวยด้วย Python

ติดตั้ง dependency จากโฟลเดอร์ repository:

```bash
python -m pip install -r requirements.txt
python examples/lotto.py --category hanoi
```

โค้ดตัวอย่างสั้น:

```python
import os
import requests

response = requests.get(
    "https://api.supapongai.com/api/v1/lotto/huay",
    headers={"X-API-KEY": os.environ["LOTTO_API_KEY"]},
    params={"type": "hanoi"},
    timeout=30,
)
response.raise_for_status()
payload = response.json()
if payload.get("success") is False:
    raise RuntimeError("API returned success=false")
for item in payload.get("data", []):
    print(item.get("nameTh"), item.get("top3"), item.get("bottom2"))
```

[ดูตัวอย่าง Python ครบทุกหมวด](examples/lotto.py) — เลือก `all`, `government`, `hanoi`, `laos`, `yeekee`, `stock` และ `thaiyen` รวมถึงหมวดเพิ่มเติมในตาราง Endpoint ด้านล่าง

```bash
python examples/lotto.py --category government
python examples/lotto.py --category thaiyen --limit 5
python examples/lotto.py --category thaiyen --date 2026-09-11
```

วันที่ด้านบนเป็นตัวอย่างรูปแบบการเรียก ไม่ใช่การยืนยันว่ามีข้อมูลในวันนั้น

### 4. ใช้กับ Node.js

ตัวอย่างนี้ใช้ `fetch` ที่มีใน Node.js 22 ขึ้นไป และอ่านคีย์จาก environment เดียวกัน:

```bash
node examples/lotto.mjs hanoi
node examples/lotto.mjs government
```

[เปิดโค้ด Node.js](examples/lotto.mjs)

<a id="endpoints"></a>
## 🧩 Endpoint ผลหวย

เส้นทางในหัวข้อนี้เป็น **SweetieSS API** ใช้ `GET` ต่อจาก Base URL และต้องส่ง `X-API-KEY` สำหรับส่วนฟรีดู [Free API](#free-government-api)

- **หวยรวม:** `/lotto/huay` — ข้อมูลรวม เช่น ฮานอย ลาว และกลุ่ม VIP
- **หวยฮานอย:** `/lotto/huay?type=hanoi`
- **หวยลาว:** `/lotto/huay?type=laos`
- **หวยรัฐบาลไทย:** `/lotto`
- **หวยยี่กี:** `/lotto/yeekee`
- **หวยหุ้น:** `/lotto/stock`
- **หวยไทยเย็น:** `/lotto/thaiyen` — รองรับการเลือกวันที่และแบ่งหน้า ตามคู่มือต้นทาง

[อ่านพารามิเตอร์และรายละเอียดเพิ่มเติม](docs/api-reference.md)

### รหัสค่าย ผลรายงวด ปฏิทิน และเลขเด็ด

| ต้องการข้อมูล | GET | ตัวเลือกใน Python และ Node.js |
|---|---|---|
| รายชื่อค่ายและช่วงข้อมูลย้อนหลัง | `/lotto/history/types` | `types` |
| รายชื่อค่ายหวยรวม | `/lotto/huay/types` | `huay-types` |
| ผลฮานอยปกติรายค่าย | `/lotto/huay/xsktvnnormal` | `provider --slug xsktvnnormal` |
| หวยรัฐบาลงวดเดียว | `/lotto?date=2026-12-01` | `government --date 2026-12-01` |
| ลาวสตาร์ย้อนหลัง | `/lotto/history?slug=laostar&limit=10&offset=0` | `history --slug laostar --limit 10 --offset 0` |
| ปฏิทินหวยรัฐบาล | `/lotto/schedule?year=2569` | `schedule --year 2569` |
| เลขเด็ดจากบทความ | `/lotto/lucky-numbers` | `lucky` |

ตั้งค่า `LOTTO_API_KEY` ก่อนรัน เลือกใช้ Python หรือ Node.js ได้ทุกเส้น โดยใช้ตัวเลือกชุดเดียวกันหลังชื่อหมวด

```bash
python examples/lotto.py --category types
python examples/lotto.py --category history --slug laostar --date-from 2026-12-01 --date-to 2026-12-12
python examples/lotto.py --category schedule --year 2569
node examples/lotto.mjs huay-types
node examples/lotto.mjs provider --slug xsktvnnormal
node examples/lotto.mjs history --kind stock --limit 10
node examples/lotto.mjs lucky
```

ดู [พารามิเตอร์และวิธีอ่าน JSON](docs/api-reference.md) หรือ [ดาวน์โหลด AI Skill](https://app.supapongai.com/docs/lotto/lotto-api-skill.zip)

## 🌏 API ผลหวยแยกตามประเภท

เลือกหมวดที่ต้องการจากตัวอย่างด้านล่าง ทุกคำสั่งในหัวข้อนี้ใช้คีย์ SweetieSS หมวด `lotto` ผ่าน environment variable `LOTTO_API_KEY` ส่วน API ฟรีแบบ scrape ใช้สำหรับหวยรัฐบาลตาม [คู่มือส่วนฟรี](docs/free-government-api.md)

<a id="hanoi-api"></a>
### API หวยฮานอย — Hanoi Lottery API

ดึงผลหวยฮานอยผ่าน `GET /lotto/huay?type=hanoi` สำหรับนำชื่อรายการ เลข 3 ตัวบน เลข 2 ตัวล่าง และเวลาที่มีใน response ไปแสดงบนเว็บ หากต้องการรายการย่อย เช่น ฮานอยเช้า ให้ตรวจ `nameTh` และ `slug` ของข้อมูลที่ API ส่งจริง

```bash
python examples/lotto.py --category hanoi
```

<a id="laos-api"></a>
### API หวยลาว — Laos Lottery API

ดึงผลหวยลาวผ่าน `GET /lotto/huay?type=laos` แล้วแยกรายการตามชื่อและประเภทที่ตอบกลับ สำหรับความครอบคลุมลาวพัฒนา ลาวสามัคคี และลาว VIP ให้ตรวจรายการปัจจุบันกับผู้ให้บริการ ไม่ควรสมมติว่าทุกชื่อจะอยู่ในตัวกรอง `laos` เสมอ

```bash
python examples/lotto.py --category laos
```

<a id="yeekee-api"></a>
### API หวยยี่กี / หวยยีกี่ — Yeekee Lottery API

ใช้ `GET /lotto/yeekee` เพื่อขอข้อมูลหวยยี่กี ตรวจรอบ วันที่ และโครงสร้าง `data` จาก response ก่อนแสดงผล คู่มือนี้ยังไม่ได้ยืนยันจำนวนรอบหรือความครอบคลุมของทุกผู้ให้บริการยี่กี

```bash
python examples/lotto.py --category yeekee
```

<a id="stock-api"></a>
### API หวยหุ้น — Stock Lottery Results API

ใช้ `GET /lotto/stock` สำหรับข้อมูลหมวดหวยหุ้น ตรวจชื่อรายการและวันที่จากผลตอบกลับ หน้าบริการกล่าวถึงหุ้นต่างประเทศหลายตลาด แต่รายการที่ใช้งานได้จริงให้ตรวจตามแพ็กเกจและข้อมูลปัจจุบัน

```bash
python examples/lotto.py --category stock
```

<a id="thaiyen-api"></a>
### API หวยไทยเย็น — Thai Evening Lottery API

ใช้ `GET /lotto/thaiyen` เพื่อขอข้อมูลไทยเย็น พร้อมเลือกงวดด้วย `date` หรือแบ่งหน้าด้วย `limit` และ `offset` ตามคู่มือต้นทาง รายละเอียดอยู่ใน [API reference](docs/api-reference.md)

```bash
python examples/lotto.py --category thaiyen --limit 5
```

<a id="all-lottery-api"></a>
### API หวยรวม — รวมข้อมูลหลายหมวด

`GET /lotto/huay` คืนชุดหวยรวมตามที่บริการมีให้ เช่น กลุ่มฮานอย ลาว และ VIP ส่วนรัฐบาล ยี่กี หุ้น และไทยเย็นมี endpoint แยก ไม่ควรตีความว่าคำสั่งนี้ดึงทุก endpoint พร้อมกัน

```bash
python examples/lotto.py --category all
```

คำว่า “หวยรวม” หมายถึงรายการที่แหล่งข้อมูลรองรับ ไม่ใช่การรับประกันว่ามีหวยทุกชนิดทั่วโลก สำหรับหวยมาเลย์ ธกส. ออมสิน หรือหมวดอื่นที่ไม่ได้มีเส้นทางระบุในคู่มือชุดนี้ ให้ยืนยัน endpoint และสิทธิ์เข้าถึงกับ [ผู้ให้บริการ](https://supapongai.com/lottery-api/) ก่อนเชื่อมต่อ

<a id="response-example"></a>
## ✨ ตัวอย่าง JSON ผลหวย

**ข้อมูลจำลองเพื่ออธิบายรูปแบบ ไม่ใช่ผลหวยล่าสุด** ดัดแปลงจากตัวอย่างในคู่มือ โดยให้ `total` สอดคล้องกับจำนวนรายการตัวอย่าง

```json
{
  "success": true,
  "total": 1,
  "data": [
    {
      "slug": "xsktvn",
      "nameTh": "ฮานอยเช้า",
      "type": "hanoi",
      "top3": "617",
      "bottom2": "98",
      "time": "08:30",
      "flag": "vietnam",
      "updatedAt": "2026-08-09T16:00:00+07:00",
      "stale": false
    }
  ]
}
```

- `nameTh` และ `type`: ชื่อภาษาไทยและประเภทของรายการ
- `top3` และ `bottom2`: เลข 3 ตัวบนและ 2 ตัวล่าง เก็บเป็น string เพื่อรักษาเลขศูนย์นำหน้า เช่น `"007"`
- `time` และ `updatedAt`: เวลาและข้อมูลการอัปเดตที่มากับรายการ
- `stale`: สถานะที่ปรากฏในตัวอย่างต้นทาง ควรตรวจความหมายและเงื่อนไขล่าสุดใน API Docs ของบัญชีผู้ใช้

รูปแบบนี้เป็นตัวอย่างของ `/lotto/huay` เท่านั้น อย่าสมมติว่าทุก endpoint คืนโครงสร้างเหมือนกัน ตรวจวันที่และสถานะก่อนแสดงคำว่า “ล่าสุด” ให้ผู้ใช้

<a id="errors"></a>
## 🛠️ ข้อผิดพลาดที่พบบ่อย

คู่มือที่ได้รับระบุสถานะต่อไปนี้:

- **403:** คีย์ไม่ถูกต้อง ไม่ใช่หมวด `lotto` หรือหมดอายุ
- **429:** เรียกเกินโควตาต่อวัน ให้ตรวจแพ็กเกจและลดจำนวนคำขอ
- **503:** บริการยังไม่พร้อม ให้จัดการข้อความแจ้งผู้ใช้และลองใหม่อย่างเหมาะสม

ตัวอย่าง client ตรวจ HTTP status และกำหนด timeout เมื่อไม่พบผลให้ตรวจวันที่และรหัสค่ายก่อนเรียกซ้ำ

<a id="faq"></a>
## 💬 คำถามที่พบบ่อย

### API ผลหวยนี้ใช้ฟรีไหม?

ส่วน Free Government Lottery API รันเองได้โดยไม่ใช้คีย์ ส่วนบริการ SweetieSS API ต้องใช้คีย์และมีเงื่อนไขแพ็กเกจ ดู [ราคาและรายละเอียดล่าสุด](https://supapongai.com/lottery-api/) ก่อนสมัคร

### ดูผลหวยวันนี้โดยไม่เขียนโปรแกรมได้ไหม?

ได้ ไปที่ [หน้าผลหวย](https://supapongai.com/ผลหวย/) และตรวจวันที่ของแต่ละรายการบนเว็บไซต์

### ดึงผลหวยฮานอยหรือหวยลาวอย่างไร?

เรียก `/lotto/huay` พร้อม query `type=hanoi` หรือ `type=laos` หรือดึงชุดรวมแล้วกรองฟิลด์ `type` ในระบบของคุณ

### รองรับผลหวยย้อนหลังไหม?

รองรับผ่าน `GET /lotto/history` ใช้ `GET /lotto/history/types` ตรวจรหัสและช่วงงวดที่มีของแต่ละค่าย ยี่กีแยกตามเวลาที่พบผล

### ใช้กับ WordPress, LINE หรือ Discord ได้ไหม?

สามารถนำตัวอย่างการเรียก HTTPS API ไปต่อในระบบฝั่ง server ได้ หน้าบริการมีรายละเอียด WordPress Plugin เพิ่มเติม Repository นี้ยังไม่ได้รวมปลั๊กอินหรือบอตสำเร็จรูป

### เป็น API ของสำนักงานสลากกินแบ่งรัฐบาลหรือไม่?

เอกสารชุดนี้อธิบายบริการของ SweetieSS / SupapongAI ไม่ได้ระบุว่าเป็น API ทางการของสำนักงานสลากกินแบ่งรัฐบาล

<a id="english-overview"></a>
## 🌏 English overview

**Thai Lottery Results API** is a developer guide and client example repository for the SweetieSS API Portal by SupapongAI. It documents JSON requests for Thai government lottery results, Hanoi lottery, Laos lottery, Yeekee, stock lottery and Thai evening results.

Use `https://api.supapongai.com/api/v1` with an `X-API-KEY` header authorized for the `lotto` category. Start with the [Python example](examples/lotto.py), [Node.js example](examples/lotto.mjs), or [endpoint reference](docs/api-reference.md).

The repository also includes a **free, self-hosted Thai government lottery scraper API**, with no API key required. Run `python -m free_api.server` and call `http://127.0.0.1:8080/latest`. It reads four core prize groups from Sanook, includes source attribution, and caches results for five minutes. No public free hosted endpoint is provided.

The separate SweetieSS integration examples require a provider API key; authenticated requests have not been verified for this package. The free scraper was tested against live source pages on November 30, 2026. See the [free API guide](docs/free-government-api.md) for coverage and limitations.

## 📚 แหล่งข้อมูล

เรียบเรียงจากคู่มือ `lotto-python-guide (1).html` ที่ผู้จัดทำให้มา และหน้าเว็บไซต์ต่อไปนี้ ตรวจเอกสารวันที่ **30 พฤศจิกายน 2026**:

- [ผลหวย — SupapongAI](https://supapongai.com/ผลหวย/)
- [Lottery API — รายละเอียดบริการ](https://supapongai.com/lottery-api/)
- API Docs ภายใน SweetieSS API Portal: Admin → API Docs → หมวดหวย ตามคำแนะนำในคู่มือต้นทาง

หากข้อมูลใน repository ไม่ตรงกับระบบ ให้ตรวจเอกสารบริการปัจจุบันก่อนใช้งาน และรายงานปัญหาพร้อม endpoint, HTTP status และข้อมูลตัวอย่างที่ลบคีย์ออกแล้ว

---

<div align="center">

**สร้างหน้าผลหวยของคุณ เริ่มจากข้อมูลที่เชื่อมต่อได้ 🌷**

[ดูผลหวย](https://supapongai.com/ผลหวย/) · [รู้จัก Lottery API](https://supapongai.com/lottery-api/)

</div>
