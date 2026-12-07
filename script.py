# script.py

import csv

def procesar_csv(archivo_entrada, archivo_salida):
    with open(archivo_entrada, 'r') as f_in, open(archivo_salida, 'w') as f_out:
        reader = csv.reader(f_in)
        writer = csv.writer(f_out)
        for row in reader:
            writer.writerow([col.upper() for col in row])

if __name__ == "__main__":
    procesar_csv('data/entrada.csv', 'data/salida.csv')
