
from fastapi import FastAPI, HTTPException
from car import Car
from garage import Garage

app = FastAPI(
    title="AUTOHUB",
    description="Всё об автомобилях. В одном месте.",
    version="0.1.0"
)

garage = Garage()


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
        raise HTTPException(
            status_code=404,
            detail="Автомобиль не найден"
        )
    return car
