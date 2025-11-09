from fastapi import FastAPI, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os
from backend.agents.master_agent import MasterAgent

# ======================================
#  ENVIRONMENT SETUP
# ======================================
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise EnvironmentError(
        "❌ Missing GEMINI_API_KEY. Please set it in your .env file before running the backend."
    )

# ======================================
#  FASTAPI INITIALIZATION
# ======================================
app = FastAPI(
    title="BFSI Loan Chatbot Backend",
    description="Agentic AI-driven loan assistant prototype for Techathon BFSI problem.",
    version="1.1.2"
)

# Allow frontend connection (CORS setup)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # You can later restrict this to your frontend URL for security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ======================================
#  INITIALIZE MASTER AGENT
# ======================================
master_agent = MasterAgent(GEMINI_API_KEY)

# ======================================
#  ROUTES
# ======================================

@app.get("/")
async def root():
    """Basic root endpoint to verify backend is running."""
    return {"message": "✅ BFSI Loan Chatbot Backend is running successfully!"}


@app.post("/chat")
async def chat_with_bot(user_input: str = Form(...)):
    """
    Main conversational entrypoint for the frontend chatbot.
    Accepts user_input via multipart/form-data.
    """
    try:
        response = master_agent.handle_message(user_input)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/upload-salary-slip")
async def upload_salary(file: UploadFile, customer_id: str = Form(...)):
    """
    Handles salary slip upload for underwriting verification.
    Requires both 'file' and 'customer_id' fields.
    Triggers MasterAgent to re-evaluate loan eligibility or approval.
    """
    try:
        upload_dir = os.path.join("backend", "data", "uploads")
        os.makedirs(upload_dir, exist_ok=True)

        file_path = os.path.join(upload_dir, file.filename)
        with open(file_path, "wb+") as f:
            f.write(await file.read())

        # Process salary upload (synchronous method — no await)
        result_msg = master_agent.handle_salary_upload(customer_id, file_path)

        return {
            "file_path": file_path,
            "message": "📄 File uploaded successfully.",
            "agent_response": result_msg
        }

    except Exception as e:
        import traceback
        print("\n===== UPLOAD ERROR TRACEBACK =====")
        traceback.print_exc()
        print("==================================\n")
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")


@app.get("/health")
async def health_check():
    """Health check route for CI/CD or uptime monitoring."""
    return {"status": "ok", "gemini_key_loaded": bool(GEMINI_API_KEY)}


# ======================================
#  MAIN EXECUTION ENTRYPOINT
# ======================================
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
