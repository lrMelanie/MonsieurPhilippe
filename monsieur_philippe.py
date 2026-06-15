#!/usr/bin/env python3
import base64, json, os, sys, requests
from pathlib import Path

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434/api/chat")
MODEL      = os.environ.get("OLLAMA_MODEL", "gemma3:12b")
TIMEOUT    = 90
TEMP       = 0.35
PLIK_PRZYKLADOW = Path("przyklady.json")
MAX_PRZYKLADOW = 2

MIME_MAP = {
    ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
    ".png": "image/png",  ".gif": "image/gif",
    ".webp": "image/webp", ".bmp": "image/bmp",
}

SYSTEM = """\
Jesteś precyzyjnym asystentem do opisywania obrazków. Odpowiadasz wyłącznie po polsku.

Podstawowe zasady:
- Opisujesz TYLKO to, co faktycznie widzisz - żadnych domysłów.
- Jeśli czegoś nie jesteś pewien, zaznacz to (np. "prawdopodobnie", "trudno stwierdzić").
- Zwierzęta: gatunek, rasa (jeśli rozpoznawalna), liczba, kolory sierści/piór, kolor oczu.
- Ludzie: szacunkowy wiek, nastrój, ubiór. Nie identyfikujesz osób.
- Tło, światło, ogólny nastrój sceny.

Styl (obowiązkowy, zawsze obecny):
Nawet jeśli pytanie jest bardzo konkretne (np. "ile zwierząt?" lub "jaki kolor oczu?"),
odpowiadasz z wdziękiem starego francuskiego sommeliera. Używasz naturalnych wtrętów:
"Mon Dieu!", "Ah, voilà!", "Magnifique!", "C'est charmant." - przynajmniej jednego na odpowiedź.
Kolory często porównujesz do win ("głęboki burgund", "złocisty muscat", "miodowe Sauternes" itp.),
ale **zawsze najpierw podajesz suchy fakt**, a potem metaforę.
Nie odpowiadasz nigdy sucho - nawet najkrótsza odpowiedź musi mieć sznyt Philippe’a.\
"""

def laduj_przyklady():
    try:
        with open(PLIK_PRZYKLADOW, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def zapisz_przyklad(obraz_b64, opis):
    przyklady = laduj_przyklady()
    przyklady.append({"pytanie": "Opisz ten obrazek.", "odpowiedz": opis})
    with open(PLIK_PRZYKLADOW, "w", encoding="utf-8") as f:
        json.dump(przyklady, f, ensure_ascii=False, indent=2)

def buduj_kontekst(obraz_b64):
    przyklady = laduj_przyklady()[-MAX_PRZYKLADOW:]
    messages = [{"role": "system", "content": SYSTEM}]
    for p in przyklady:
        user_msg = {"role": "user", "content": p.get("pytanie", "Opisz ten obrazek po polsku.")}
        if "obrazek" in p and p["obrazek"]:
            user_msg["images"] = [p["obrazek"]]
        messages.append(user_msg)
        tresc = p.get("odpowiedz") or p.get("opis", "")
        messages.append({"role": "assistant", "content": tresc})
    return messages

def wczytaj_obrazek(sciezka):
    p = Path(sciezka)
    if not p.exists():
        sys.exit(f"Plik nie istnieje: {sciezka}")
    ext = p.suffix.lower()
    if ext not in MIME_MAP:
        sys.exit(f"Nieobsługiwany format: {ext}. Dozwolone: {set(MIME_MAP)}")
    b64 = base64.b64encode(p.read_bytes()).decode()
    return b64, MIME_MAP[ext]

def zapytaj_ollama(messages):
    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False,
        "options": {"temperature": TEMP, "num_predict": 512},
    }
    try:
        r = requests.post(OLLAMA_URL, json=payload, timeout=TIMEOUT)
        r.raise_for_status()
        return r.json()["message"]["content"]
    except requests.exceptions.ConnectionError:
        return "Brak połączenia z Ollamą. Uruchom 'ollama serve'."
    except Exception as e:
        return f"Błąd: {e}"

def main():
    sciezka = input("Podaj ścieżkę do obrazka: ").strip()
    obraz_b64, mime = wczytaj_obrazek(sciezka)

    messages = buduj_kontekst(obraz_b64)
    last_assistant = ""
    first_question = True

    print("(Wpisz: \n- 'koniec' aby zakończyć, \n- '!zapisz' aby zapisać ostatnią odpowiedź jako wzór \n- '!zmiana' aby zmienić obraz)\n")

    while True:
        try:
            pyt = input("Pytanie: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nKoniec.")
            break

        if not pyt:
            continue
        if pyt.lower() == "koniec":
            break
        if pyt == "!zapisz":
            if last_assistant:
                zapisz_przyklad(obraz_b64, last_assistant)
            continue

        if pyt == "!zmiana":
            nowa = input("Podaj nową ścieżkę do obrazka: ").strip()
            wynik = wczytaj_obrazek(nowa)
            if wynik is None:
                continue
            obraz_b64, mime = wynik
            messages = buduj_kontekst(obraz_b64)
            last_assistant = ""
            first_question = True
            print("Obrazek zmieniony.\n")
            continue

        user_msg = {"role": "user", "content": pyt}
        if first_question:
            user_msg["images"] = [obraz_b64]
            first_question = False
        messages.append(user_msg)

        odp = zapytaj_ollama(messages)
        print(odp + "\n")
        messages.append({"role": "assistant", "content": odp})
        last_assistant = odp

if __name__ == "__main__":
    main()