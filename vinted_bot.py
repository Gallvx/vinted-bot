
import requests
import time
import os

# Impostazioni di ricerca (modifica qui se vuoi cambiare i filtri)
FILTRO_FELPE_CARHARTT = True
MAX_PREZZO_FELPE_CARHARTT = 20
TAGLIE_OK = ['S', 'M', 'L', 'XL']

# Webhook Discord dal env
WEBHOOK_URL = os.getenv('DISCORD_WEBHOOK_URL')

if not WEBHOOK_URL:
    print("ERRORE: Variabile DISCORD_WEBHOOK_URL non impostata")
    exit(1)

def cerca_vinted():
    # Qui metti la tua logica per cercare gli articoli su Vinted
    # Per esempio fai richieste HTTP a Vinted e filtra i risultati in base a prezzo, taglia ecc.
    # Questa è una demo finta:
    nuovi_articoli = [
        {
            'titolo': 'Felpa Carhartt nera XL',
            'prezzo': 19,
            'link': 'https://www.vinted.it/felpa-carhartt-nera-xl',
            'taglia': 'XL'
        },
        {
            'titolo': 'Maglione Ralph Lauren M',
            'prezzo': 20,
            'link': 'https://www.vinted.it/maglione-ralph-lauren-m',
            'taglia': 'M'
        }
    ]
    # Filtra gli articoli
    articoli_filtrati = []
    for art in nuovi_articoli:
        if art['taglia'] in TAGLIE_OK and art['prezzo'] <= MAX_PREZZO_FELPE_CARHARTT:
            articoli_filtrati.append(art)
    return articoli_filtrati

def invia_discord(articolo):
    data = {
        "content": f"Nuovo articolo trovato:\n{articolo['titolo']} - Prezzo: €{articolo['prezzo']}\nLink: {articolo['link']}"
    }
    response = requests.post(WEBHOOK_URL, json=data)
    if response.status_code == 204:
        print(f"Notifica inviata per: {articolo['titolo']}")
    else:
        print(f"Errore invio notifica: {response.status_code}")

def main():
    print("Bot Vinted avviato...")
    while True:
        articoli = cerca_vinted()
        for art in articoli:
            invia_discord(art)
        time.sleep(300)  # aspetta 5 minuti

if __name__ == "__main__":
    main()
