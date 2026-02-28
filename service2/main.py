from fastapi import FastAPI
import httpx

app = FastAPI()

SERVICE1_URL = "http://service1:8000"

@app.get("/")
def root():
    return {"message": "Service 2 - Report Generator is running"}

@app.get("/report/{target}")
async def report(target: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{SERVICE1_URL}/scan/{target}")
        scan_result = response.json()
    
    return {
        "target": target,
        "report": {
            "total_vulnerabilities": len(scan_result["vulnerabilities"]),
            "high_severity": len([v for v in scan_result["vulnerabilities"] 
                                  if v["severity"] == "HIGH"]),
            "details": scan_result["vulnerabilities"],
            "recommendation": "Patch required" if any(
                v["severity"] == "HIGH" 
                for v in scan_result["vulnerabilities"]) else "Monitor"
        }
    }