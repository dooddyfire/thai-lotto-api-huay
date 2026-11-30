# API reference · ผลหวย

[กลับ README](../README.md)

Base URL: `https://api.supapongai.com/api/v1`

Authentication: `X-API-KEY` หมวด `lotto` ทุกคำขอ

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

- `403`: API Key ผิด ไม่ใช่หมวด lotto หรือหมดอายุ
- `429`: เกินโควตาต่อวันตามคู่มือ
- `503`: บริการยังไม่พร้อม

ข้อมูลนี้เป็นการสรุปเอกสารที่ได้รับ ไม่ใช่ผลทดสอบ API สด ตรวจข้อมูลปัจจุบันที่ [หน้าบริการ](https://supapongai.com/lottery-api/) และ API Docs ภายในบัญชี
