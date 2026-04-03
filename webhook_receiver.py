# webhook_receiver.py
from fastapi import FastAPI, File, UploadFile, Form
import uvicorn, json, os, time

app = FastAPI()
os.makedirs("alerts", exist_ok=True)

@app.post("/webhook")
async def webhook(payload: str = Form(...), image: UploadFile = File(None)):
    data = json.loads(payload)
    ts = int(time.time())
    print("ALERT:", data)
    # Save the face image locally
    if image:
        path = f"alerts/alert_{data.get('person_id','unknown')}_{ts}.jpg"
        contents = await image.read()
        with open(path, "wb") as f:
            f.write(contents)
        print("Saved face crop to", path)
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9001)
