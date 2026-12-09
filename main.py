
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from car import Car
from garage import Garage
from repair import Repair
from diagnostics import diagnose

app = FastAPI(
    title="AUTOHUB",
    description="Всё об автомобилях. В одном месте.",
    version="0.1.0"
)

garage = Garage()
repairs = []


class DiagnosticRequest(BaseModel):
    symptom: str


@app.get("/")
def home():
    return {
        "project": "AUTOHUB",
        "status": "online",
        "message": "Добро пожаловать в AUTOHUB!"
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/garage/cars")
def add_car(car: Car):
    return garage.add_car(car)


@app.get("/garage/cars")
def get_cars():
    return garage.get_cars()


@app.get("/garage/cars/{car_id}")
def get_car(car_id: int):
    car = garage.get_car(car_id)
    if car is None:
        raise HTTPException(404, "Автомобиль не найден")
    return car


@app.post("/repairs")
def add_repair(repair: Repair):
    if garage.get_car(repair.car_id) is None:
        raise HTTPException(404, "Автомобиль не найден")
    repair.id = len(repairs) + 1
    repairs.append(repair)
    return repair


@app.get("/repairs/{car_id}")
def get_repairs(car_id: int):
    if garage.get_car(car_id) is None:
        raise HTTPException(404, "Автомобиль не найден")
    return [
        repair for repair in repairs
        if repair.car_id == car_id
    ]


@app.post("/diagnostics")
def run_diagnostics(request: DiagnosticRequest):
    if not request.symptom.strip():
        raise HTTPException(400, "Опиши неисправность")
    return diagnose(request.symptom)
