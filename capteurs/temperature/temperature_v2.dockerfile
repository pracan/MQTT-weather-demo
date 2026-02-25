FROM python:3-alpine
RUN pip install paho-mqtt
WORKDIR /app
COPY data_akima_extract.csv ./temperature_data.csv
COPY temperature_sensor_v2.py ./temperature_sensor.py
CMD ["python", "temperature_sensor.py"]
