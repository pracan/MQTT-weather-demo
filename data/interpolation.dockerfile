FROM python:3-alpine
RUN pip install matplotlib pandas scipy
WORKDIR /app
COPY cleaned_weather.csv .
COPY interpolation_v2.py .
CMD ["python", "interpolation_v2.py", "cleaned_weather.csv", "T", "2020-01-01 00:00:00", "1", "60", "/output/output_simulated_data.csv", "/output/graphique.png"]