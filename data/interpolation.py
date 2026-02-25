import pandas as pd
import argparse

def simulate_sensor_data(csv_file_path, column_name, start_datetime, emission_interval_minutes, total_duration_minutes):
    # Charger les données depuis le fichier CSV
    df = pd.read_csv(csv_file_path)
    df['date'] = pd.to_datetime(df['date'])
    df.set_index('date', inplace=True)

    # Rééchantillonner les données à l'intervalle d'émission spécifié
    df_resampled = df.resample(f'{emission_interval_minutes}min').mean()

    # Interpoler les valeurs manquantes
    df_interpolated = df_resampled.interpolate(method='linear').round(2)

    # Filtrer les données pour la durée totale spécifiée à partir de la date de début
    start_time = pd.to_datetime(start_datetime)
    end_time = start_time + pd.Timedelta(minutes=total_duration_minutes)
    df_filtered = df_interpolated[start_time:end_time]

    # Select the 'date' column and the specified column
    output_df = df_filtered[[column_name]].copy()
    
    return output_df

def main():
    parser = argparse.ArgumentParser(description='Simuler les données d\'un capteur météorologique.')
    parser.add_argument('csv_file_path', type=str, help='Chemin vers le fichier CSV contenant les données.')
    parser.add_argument('column_name', type=str, help='Nom de la colonne choisie en sortie.')
    parser.add_argument('start_datetime', type=str, help='Date et heure de début de la simulation (format: YYYY-MM-DD HH:MM:SS).')
    parser.add_argument('emission_interval_minutes', type=int, help='Intervalle d\'émission du capteur en minutes.')
    parser.add_argument('total_duration_minutes', type=int, help='Durée totale de la simulation en minutes.')
    parser.add_argument('output_file_path', type=str, help='Chemin vers le fichier de sortie CSV.')

    args = parser.parse_args()

    # Exécuter la simulation
    result = simulate_sensor_data(args.csv_file_path, args.column_name, args.start_datetime, args.emission_interval_minutes, args.total_duration_minutes)

    # Sauvegarder les résultats dans un fichier CSV
    result.to_csv(args.output_file_path, index=True)
    print(f"Les données simulées ont été sauvegardées dans {args.output_file_path}")

if __name__ == "__main__":
    main()
