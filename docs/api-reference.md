# API reference · ผลหวย

[กลับ README](../README.md)

Base URL: `https://api.supapongai.com/api/v1`

Authentication: `X-API-KEY` หมวด `lotto` ทุกคำขอ

<a href="https://app.supapongai.com/docs/lotto/index.html"><img src="../assets/open-manual.svg" width="246" height="50" alt="เปิดคู่มือและทดลอง API ทั้ง 5 หมวด" /></a>
<a href="https://app.supapongai.com/docs/lotto/Lotto-API-Manual.docx"><img src="../assets/download-docx.svg" width="230" height="50" alt="ดาวน์โหลดคู่มือ DOCX" /></a>

[คู่มือสำหรับ AI](../skills/lotto-api/SKILL.md)

## รหัสค่ายและผลเฉพาะงวด

- `GET /lotto/history/types` คืน `data[]` พร้อม `kind`, `slug`, `name`, `first_date`, `last_date` และจำนวนงวด `total` โดย `total` ระดับบนสุดนับจำนวนค่าย ยี่กีแยกใน `yeekee_observations`
- `GET /lotto/huay/types` คืนรายชื่อหวยรวม กรองด้วย `?type=hanoi` หรือ `?type=laos` ได้
- `GET /lotto/huay/{slug}` เช่น `/lotto/huay/xsktvnnormal` คืน `data` เป็นอ็อบเจ็กต์เดียว ตรวจ `drawDate` และ `stale` ก่อนใช้ `top3` และ `bottom2` เก็บเลขเป็นข้อความเพื่อรักษาศูนย์นำหน้า
- `GET /lotto?date=2026-12-01` คืน `draw_date`, `first_reward`, `front3`, `last3`, `last2` ที่ระดับบนสุด ถ้าไม่ส่งวันที่จะได้งวดล่าสุด

## หวยย้อนหลัง

```bash
curl --fail-with-body -H "X-API-KEY: $LOTTO_API_KEY" 'https://api.supapongai.com/api/v1/lotto/history?slug=laostar&date_from=2026-12-01&date_to=2026-12-12&limit=10&offset=0'
```

เลือก `slug` รายค่าย หรือ `kind` รายกลุ่ม (thai, huay, stock, thaiyen, yeekee) ค่าเริ่มต้นเป็นหวยรัฐบาล ระบุ `date` วันเดียวหรือช่วง `date_from` ถึง `date_to` รวมวันต้นและปลาย ใช้ ค.ศ. YYYY-MM-DD

อ่าน `data[]` จากใหม่ไปเก่า ดู `draw_date`, `full_number`, `top3`, `bottom2` ตามที่มี กำหนด `limit` 1–500 (ค่าเริ่มต้น 30) และ `offset` เริ่ม 0 ถ้า `has_more=true` ให้เพิ่ม offset ตามจำนวนผลที่ได้รับ หยุดเมื่อไม่พบข้อมูลหรือหมดหน้า

ยี่กีใช้ `slug=yeekee` ดู `round` กับ `seen_at` (UTC) โดย `draw_date=null` ตัวกรองวันที่อิงเวลาที่พบผลในเขต Asia/Bangkok

## ปฏิทินหวยรัฐบาล

```bash
curl --fail-with-body -H "X-API-KEY: $LOTTO_API_KEY" 'https://api.supapongai.com/api/v1/lotto/schedule?year=2569'
```

ต้องส่ง `year` เป็น พ.ศ. หรือ ค.ศ. (1900–2300 ค.ศ.) อ่านวันงวดจริงจาก `items[].date` พร้อม `weekday`, `iso_weekday` และ `source` ตรวจ `status` ที่เป็น indicative (เบื้องต้น), announced (ตามประกาศ) หรือ historical (ย้อนหลัง) และตรวจ `updated_at` ก่อนใช้ข้อมูลวันเลื่อนงวด

## เลขเด็ดจากข่าว

```bash
curl --fail-with-body -H "X-API-KEY: $LOTTO_API_KEY" 'https://api.supapongai.com/api/v1/lotto/lucky-numbers'
```

ไม่ต้องระบุพารามิเตอร์ กรอง `articles[]` ตาม `draw_date` อ่าน `title`, `source`, `published_at` และ `groups[].label` คู่กับ `groups[].numbers` ข้ามรายการที่ไม่มีเลขหรือ `extraction_status=needs_review` แยกเลขจากข่าวออกจากผลรางวัลที่ประกาศแล้ว

## หวยรวม ฮานอย และลาว

`GET /lotto/huay`

ส่ง query `type=hanoi` เพื่อเลือกฮานอย หรือ `type=laos` เพื่อเลือกลาว หากไม่ส่งจะขอชุดรวม ตามตัวอย่างในคู่มือ ฟิลด์ `type` ในชุดรวมอาจมี `hanoi`, `laos`, `vip`, `visa`, `special` และประเภทอื่น แต่คู่มือแสดงตัวอย่างการกรองผ่าน API เฉพาะฮานอยและลาว

ตัวอย่าง response อยู่ใน [README](../README.md#response-example) คู่มือไม่ได้ระบุ schema แบบบังคับครบทุกฟิลด์ จึงควรรองรับฟิลด์ที่ไม่มีค่าหรือเปลี่ยนแปลง

## หวยรัฐบาล ยี่กี และหุ้น

- `GET /lotto`: หวยรัฐบาลไทย
- `GET /lotto/yeekee`: หวยยี่กี
- `GET /lotto/stock`: หวยหุ้น

คู่มือให้ตัวอย่างเรียกและอ่าน JSON แต่ไม่ได้แจกแจง schema ครบทุกหมวด ให้ตรวจ response จริงด้วยคีย์ที่ได้รับอนุญาตก่อนเขียนตัวแปลงข้อมูล

## หวยไทยเย็น

`GET /lotto/thaiyen`

คู่มือต้นทางระบุ code `ST_SET_E` และพารามิเตอร์:

- `limit`: จำนวนงวดต่อหน้า ค่าเริ่มต้น 30 สูงสุด 500
- `offset`: จำนวนงวดที่ข้ามสำหรับ pagination
- `date`: วันที่ เช่น `2026-09-11`
- `date_from`, `date_to`: ช่วงวันที่

ตัวอย่าง:

```text
/lotto/thaiyen?limit=5
/lotto/thaiyen?limit=30&offset=30
/lotto/thaiyen?date=2026-09-11
/lotto/thaiyen?date_from=2026-09-01&date_to=2026-09-11
```

ฟิลด์ผลที่คู่มือกล่าวถึง: `top3`, `bottom2`, `last2_top`, `prize_6` ไม่ได้ระบุโครงสร้าง JSON เต็มหรือความสัมพันธ์ของพารามิเตอร์ทุกชุด จึงไม่ควรส่ง `date` และช่วงวันที่พร้อมกันโดยไม่มีการยืนยัน

## HTTP errors

- `404` ไม่พบงวดที่ขอ
- `422` ตรวจปี วันที่ และขนาดหน้า
- `403`: API Key ผิด ไม่ใช่หมวด lotto หรือหมดอายุ
- `429`: เกินโควตาต่อวันตามคู่มือ
- `503`: บริการยังไม่พร้อม

ข้อมูลนี้เป็นการสรุปเอกสารที่ได้รับ ไม่ใช่ผลทดสอบ API สด ตรวจข้อมูลปัจจุบันที่ [หน้าบริการ](https://supapongai.com/lottery-api/) และ API Docs ภายในบัญชี
