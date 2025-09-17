from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import json
from datetime import datetime
import random
import os
from pathlib import Path

# Get the directory where this file is located
current_file = Path(__file__)
current_dir = current_file.parent

app = FastAPI(title="SOC Metrics Dashboard", version="1.0.0")

# Create directories if they don't exist
static_dir = current_dir / "static"
templates_dir = current_dir / "templates"

static_dir.mkdir(exist_ok=True)
templates_dir.mkdir(exist_ok=True)

# Mount static files using absolute path
app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

# Templates using absolute path
templates = Jinja2Templates(directory=str(templates_dir))

# Mock data for demonstration
def get_mock_metrics():
    return {
        "total_alerts": random.randint(100, 500),
        "resolved_alerts": random.randint(80, 120),
        "pending_alerts": random.randint(10, 50),
        "mean_response_time": round(random.uniform(5.0, 15.0), 2),
        "detection_rate": round(random.uniform(85.0, 99.0), 2),
        "false_positive_rate": round(random.uniform(1.0, 8.0), 2),
        "timestamp": datetime.now().isoformat()
    }

def get_mock_workflow_status():
    statuses = ["active", "completed", "failed", "pending"]
    return {
        "workflows": [
            {
                "id": f"workflow_{i}",
                "name": f"Security Workflow {i}",
                "status": random.choice(statuses),
                "last_run": datetime.now().isoformat(),
                "success_rate": round(random.uniform(80.0, 100.0), 2)
            }
            for i in range(1, 6)
        ]
    }

def get_mock_alerts():
    alert_types = ["Malware", "Phishing", "Intrusion", "Data Breach", "Suspicious Activity"]
    severities = ["Low", "Medium", "High", "Critical"]
    
    return {
        "recent_alerts": [
            {
                "id": f"alert_{i}",
                "type": random.choice(alert_types),
                "severity": random.choice(severities),
                "timestamp": datetime.now().isoformat(),
                "status": random.choice(["new", "investigating", "resolved"]),
                "agent": f"Agent_{random.randint(1, 10)}"
            }
            for i in range(1, 11)
        ]
    }

# API Endpoints
@app.get("/api/metrics")
async def get_metrics():
    """Get SOC metrics data"""
    return get_mock_metrics()

@app.get("/api/workflows/status")
async def get_workflow_status():
    """Get workflow status data"""
    return get_mock_workflow_status()

@app.get("/api/alerts/recent")
async def get_recent_alerts():
    """Get recent alerts data"""
    return get_mock_alerts()

# Dashboard route
@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    """Serve the main dashboard page"""
    return templates.TemplateResponse("dashboard.html", {"request": request})

# Health check
@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
