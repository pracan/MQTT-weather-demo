import pandas as pd
import argparse
import matplotlib.pyplot as plt

def simulate_sensor_data(csv_file_path, column_name, start_datetime, emission_interval_minutes, total_duration_minutes):
    # Charger les données depuis le fichier CSV
    df = pd.read_csv(csv_file_path)
    df['date'] = pd.to_datetime(df['date'])
    df.set_index('date', inplace=True)

    # Rééchantillonner les données à l'intervalle d'émission spécifié
    df_resampled = df.resample(f'{emission_interval_minutes}min').mean()
    # Selectionne la colonne 'date' et la colonne 'column_name'
    df_resampled = df_resampled[[column_name]].copy()

    # Interpoler les valeurs manquantes avec différentes méthodes
    print("Début de l'interpolation linéaire")
    df_interpolated_linear = df_resampled.interpolate(method='linear').round(2)
    print("Début de l'interpolation par spline 5")
    df_interpolated_spline = df_resampled.interpolate(method='spline', order=5).round(2)
    print("Début de l'interpolation polynomiale 7")
    df_interpolated_polynomial = df_resampled.interpolate(method='polynomial', order=7).round(2)  # Approximation de PCHIP

    # 'nearest', 'zero', 'slinear', 'quadratic', 'cubic'
    print("Début des interpolations : nearest, zero, slinear, quadratic, cubic, barycentric")
    df_interpolated_nearest = df_resampled.interpolate(method='nearest').round(2)
    df_interpolated_zero = df_resampled.interpolate(method='zero').round(2)
    df_interpolated_slinear = df_resampled.interpolate(method='slinear').round(2)
    df_interpolated_quadratic = df_resampled.interpolate(method='quadratic').round(2)
    df_interpolated_cubic = df_resampled.interpolate(method='cubic').round(2)
    # 'polynomial', 'spline'
    print("Début des interpolations :  polynomial_3, spline_3")
    df_interpolated_polynomial_3 = df_resampled.interpolate(method='polynomial', order=3).round(2)
    df_interpolated_spline_3 = df_resampled.interpolate(method='spline', order=3).round(2)
    # 'piecewise_polynomial', 'pchip', 'akima', 'cubicspline'
    print("Début des interpolations : piecewise_polynomial, pchip, akima, cubicspline")
    df_interpolated_piecewise_polynomial = df_resampled.interpolate(method='piecewise_polynomial').round(2)
    df_interpolated_pchip = df_resampled.interpolate(method='pchip').round(2)
    df_interpolated_akima = df_resampled.interpolate(method='akima').round(2)
    df_interpolated_cubicspline = df_resampled.interpolate(method='cubicspline').round(2)
    

    # Filtrer les données pour la durée totale spécifiée à partir de la date de début
    start_time = pd.to_datetime(start_datetime)
    end_time = start_time + pd.Timedelta(minutes=total_duration_minutes)

    df_filtered_linear = df_interpolated_linear[start_time:end_time]
    df_filtered_spline = df_interpolated_spline[start_time:end_time]
    df_filtered_polynomial = df_interpolated_polynomial[start_time:end_time]
    # 'nearest', 'zero', 'slinear', 'quadratic', 'cubic'
    df_filtered_nearest= df_interpolated_nearest [start_time:end_time]
    df_filtered_zero= df_interpolated_zero [start_time:end_time]
    df_filtered_slinear= df_interpolated_slinear [start_time:end_time]
    df_filtered_quadratic= df_interpolated_quadratic [start_time:end_time]
    df_filtered_cubic= df_interpolated_cubic [start_time:end_time]
    # 'polynomial', 'spline'
    df_filtered_polynomial_3= df_interpolated_polynomial_3 [start_time:end_time]
    df_filtered_spline_3= df_interpolated_spline_3 [start_time:end_time]
    # 'piecewise_polynomial', 'pchip', 'akima', 'cubicspline'
    df_filtered_piecewise_polynomial= df_interpolated_piecewise_polynomial [start_time:end_time]
    df_filtered_pchip= df_interpolated_pchip [start_time:end_time]
    df_filtered_akima= df_interpolated_akima [start_time:end_time]
    df_filtered_cubicspline= df_interpolated_cubicspline [start_time:end_time]

    return df_resampled[start_time:end_time], df_filtered_linear, df_filtered_spline, df_filtered_polynomial, df_filtered_nearest, df_filtered_zero, df_filtered_slinear, df_filtered_quadratic, df_filtered_cubic, df_filtered_polynomial_3, df_filtered_spline_3, df_filtered_piecewise_polynomial, df_filtered_pchip, df_filtered_akima, df_filtered_cubicspline

def plot_and_save(df_original, df_linear, df_spline, df_polynomial, df_nearest, df_zero, df_slinear, df_quadratic, df_cubic, df_polynomial_3, df_spline_3, df_piecewise_polynomial, df_pchip, df_akima, df_cubicspline, column_name, output_image_path):
    plt.figure(figsize=(12, 6))

    # Tracer les données originales
    plt.plot(df_original.index, df_original[column_name], 'o-', label='Données originales', color='blue', alpha=0.5)

    # Tracer les données interpolées
    plt.plot(df_linear.index, df_linear[column_name], '-', label='Interpolation linéaire', color='green')
    #plt.plot(df_spline.index, df_spline[column_name], '-', label='Interpolation spline 5', color='red')                                                Spline pas adapté
    #plt.plot(df_polynomial.index, df_polynomial[column_name], '-', label='Interpolation polynomiale 7', color='purple')                                Abérations aux extrémitées
    # df_nearest, df_zero, df_slinear, df_quadratic, df_cubic
    plt.plot(df_nearest.index, df_nearest[column_name], '-', label='Interpolation nearest', color='pink')
    #plt.plot(df_zero.index, df_zero[column_name], '-', label='Interpolation zero', color='grey')
    plt.plot(df_slinear.index, df_slinear[column_name], '-', label='Interpolation slinear', color='orange')
    plt.plot(df_quadratic.index, df_quadratic[column_name], '-', label='Interpolation quadratique', color='yellow')
    #plt.plot(df_cubic.index, df_cubic[column_name], '-', label='Interpolation cubique', color='dodgerblue')                                            Doublon de cubic spline
    #  df_polynomial_3, df_spline_3
    #plt.plot(df_polynomial_3.index, df_polynomial_3[column_name], '-', label='Interpolation polynomiale_3', color='hotpink')                           Doublon
    #plt.plot(df_spline_3.index, df_spline_3[column_name], '-', label='Interpolation spline 3', color='tomato')                                         Spline pas adapté
    # df_piecewise_polynomial, df_pchip, df_akima, df_cubicspline,
    plt.plot(df_piecewise_polynomial.index, df_piecewise_polynomial[column_name], '-', label='Interpolation polynomiale par parties', color='peru')
    plt.plot(df_pchip.index, df_pchip[column_name], '-', label='Interpolation pchip', color='lavender')
    plt.plot(df_akima.index, df_akima[column_name], '-', label='Interpolation akima', color='olive')
    plt.plot(df_cubicspline.index, df_cubicspline[column_name], '-', label='Interpolation spline cubique', color='darkseagreen')

    plt.title('Comparaison des méthodes d\'interpolation')
    plt.xlabel('Date')
    plt.ylabel(column_name)
    plt.legend()
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()

    # Sauvegarder l'image
    plt.savefig(output_image_path, format='png', dpi=200, bbox_inches='tight')
    plt.close()

def main():
    parser = argparse.ArgumentParser(description='Simuler les données d\'un capteur météorologique.')
    parser.add_argument('csv_file_path', type=str, help='Chemin vers le fichier CSV contenant les données.')
    parser.add_argument('column_name', type=str, help='Nom de la colonne choisie en sortie.')
    parser.add_argument('start_datetime', type=str, help='Date et heure de début de la simulation (format: YYYY-MM-DD HH:MM:SS).')
    parser.add_argument('emission_interval_minutes', type=int, help='Intervalle d\'émission du capteur en minutes.')
    parser.add_argument('total_duration_minutes', type=int, help='Durée totale de la simulation en minutes.')
    parser.add_argument('output_file_path', type=str, help='Chemin vers le fichier de sortie CSV.')
    parser.add_argument('output_image_path', type=str, help='Chemin vers le fichier de sortie pour l\'image.')

    args = parser.parse_args()

    print("Début de la simulation : ",args.csv_file_path, args.column_name, args.start_datetime, args.emission_interval_minutes, args.total_duration_minutes)

    # Exécuter la simulation
    df_original, df_linear, df_spline, df_polynomial, df_nearest, df_zero, df_slinear, df_quadratic, df_cubic, df_polynomial_3, df_spline_3, df_piecewise_polynomial, df_pchip, df_akima, df_cubicspline = simulate_sensor_data(
        args.csv_file_path, args.column_name, args.start_datetime, args.emission_interval_minutes, args.total_duration_minutes
    )

    # Sauvegarder les résultats dans un fichier CSV (exemple avec linéaire)
    df_akima.to_csv(args.output_file_path, index=True)
    print(f"Les données simulées ont été sauvegardées dans {args.output_file_path}")

    # Tracer et sauvegarder l'image
    plot_and_save(df_original, df_linear, df_spline, df_polynomial, df_nearest, df_zero, df_slinear, df_quadratic, df_cubic, df_polynomial_3, df_spline_3, df_piecewise_polynomial, df_pchip, df_akima, df_cubicspline, args.column_name, args.output_image_path)
    print(f"Le graphique a été sauvegardé dans {args.output_image_path}")

if __name__ == "__main__":
    main()
