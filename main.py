from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# مؤقتاً للسهل: اسمح لكل المواقع (للتطوير). لاحقاً قيدها للدومين تاعك فقط
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "مرحبا من Render!"}

@app.post("/process")
async def process(payload: dict):
    name = payload.get("name", "زائر")
    age = payload.get("age", None)
    return {"greeting": f"أهلاً {name}, عمرك {age}"}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    contents = await file.read()
    # ملاحظة: تخزين الملفات على الـ filesystem في Render مؤقت (ephemeral).
    # إذا بدك تحفظ نهائياً استعمل S3 أو خدمة تخزين خارجية.
    out_path = f"/tmp/{file.filename}"
    with open(out_path, "wb") as f:
        f.write(contents)
    return {"filename": file.filename, "size": len(contents)}
