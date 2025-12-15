# main.py
from csv_reader import charger_csv
from csv_exceptions import CsvException

def main():
    chemin = "articles.csv"

    try:
        articles = charger_csv(chemin)
        for art in articles:
            print(art)
    except CsvException as e:
        print("Erreur :", e)

if __name__ == "__main__":
    main()
