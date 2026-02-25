FROM python:3-alpine
RUN pip install paho-mqtt
WORKDIR /app
COPY temperature_sensor.py .
CMD ["python", "temperature_sensor.py"]
