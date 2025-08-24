import requests, io, qrcode, base64
from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse

app = FastAPI()

# Your ImgBB API key
IMGBB_API_KEY = "719cc88b403fcaa2491261eab7ff45be"

@app.get("/")
def home():
    return {"message": "QR Code Generator + ImgBB Uploader API 🚀"}

@app.get("/qr")
def generate_and_upload_qr(text: str = Query(..., description="Text or URL to encode in QR")):
    try:
        # Generate QR
        qr = qrcode.QRCode(version=1, box_size=10, border=4)
        qr.add_data(text)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")

        # Save to buffer
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        buf.seek(0)

        # Convert to base64
        b64_img = base64.b64encode(buf.getvalue()).decode()

        # Upload to ImgBB
        url = "https://api.imgbb.com/1/upload"
        payload = {"key": IMGBB_API_KEY, "image": b64_img}
        response = requests.post(url, data=payload).json()

        if response.get("success"):
            return {"qr_url": response["data"]["url"]}
        else:
            return JSONResponse(status_code=500, content={"error": response})
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})