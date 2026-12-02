# Semestrálny projekt - Programovanie v Pythone

**Študent:** Pavlo Kovalchuk  
**Názov projektu:** Marginalia

Podrobné a aktuálne znenie zadania je na stránke predmetu:  
https://marek-horvath.github.io/python/projekt/

## Zadanie

Navrhnite a implementujte vlastný individuálny projekt v jazyku Python. Téma je voľná, projekt však musí riešiť konkrétny problém alebo poskytovať ucelenú funkcionalitu.

Projekt musí zmysluplne kombinovať minimálne **3 technologické oblasti**, napríklad:

- skriptovanie, súbory alebo automatizácia;
- GUI alebo webové používateľské rozhranie;
- HTTP a externé API;
- databáza;
- spracovanie alebo vizualizácia dát;
- web scraping alebo automatizácia prehliadača;
- web backend;
- iná primeraná Python technológia.

Samotný import knižnice sa nepočíta. Každá zvolená technológia musí riešiť reálnu časť projektu.

## Míľniky a hodnotenie

| Časť | Termín | Body |
| --- | --- | ---: |
| MVP - prvá funkčná verzia | 6. týždeň semestra | 30 |
| Finálna aplikácia | 11.-13. týždeň semestra | 40 |
| Technická dokumentácia PDF | finálne odovzdanie | 20 |
| Približne 5-minútové video | finálne odovzdanie | 10 |
| **Spolu** | | **100** |

MVP musí obsahovať reálny spustiteľný kód a základ hlavnej funkcionality. Nestačí prázdna štruktúra, mockup ani dokument s návrhom.

## Požadovaný obsah repozitára

- zdrojový kód rozdelený do zmysluplných modulov;
- tento `README.md` doplnený o informácie o projekte;
- `pyproject.toml` alebo `requirements.txt`;
- `.gitignore`;
- `.env.example`, ak projekt používa konfiguračné premenné;
- testy primerané typu projektu;
- potrebné assets alebo malé datasety;
- finálna technická dokumentácia v PDF, odporúčane v rozsahu približne 10-15 strán.

Video necommitujte ako veľký binárny súbor do Git repozitára. Spôsob jeho odovzdania bude oznámený samostatne.

## Pravidlá práce

- Commitujte priebežne. Jeden veľký commit na konci sa nepovažuje za priebežnú prácu.
- Projekt musí byť možné spustiť na inom počítači podľa návodu v README.
- Necommitujte heslá, API kľúče, tokeny, osobné dáta ani obsah súboru `.env`.
- Nepoužívajte hardcoded absolútne cesty závislé od vášho počítača.
- Ošetrite neplatné vstupy a bežné chybové situácie.
- Uprednostnite menší funkčný a kvalitný projekt pred veľkým nefunkčným riešením.

## Použitie AI

AI nástroje sú povolené. Za celý odovzdaný projekt však zodpovedáte vy. Musíte rozumieť použitému kódu, vedieť ho vysvetliť, upraviť a obhájiť svoje technické rozhodnutia.

Výraznejšie použitie AI, externých šablón, tutoriálov alebo prevzatého kódu uveďte v dokumentácii. Nepochopenie podstatnej časti riešenia môže viesť k bodovej penalizácii alebo k nesplneniu podmienok predmetu.

## Výskumné spracovanie

Odovzdaný projekt môže byť použitý na pedagogický alebo vedecký výskum. Pred spracovaním budú odstránené priame identifikátory študenta a výsledky budú prezentované iba v anonymizovanej alebo súhrnnej podobe.

---

## O projekte

### Čo projekt rieši

Štúdium z internetových zdrojov je nepohodlné: učebný materiál je rozptýlený
po rôznych weboch a PDF dokumentoch, ťažko sa z neho vyberajú dôležité časti,
ťažko sa štruktúruje a neskôr sa v ňom aj ťažko hľadá. Marginalia dáva študentovi
jedno miesto, kde si informácie rozoberie do vlastných poznámok, usporiada ich
do priečinkov a rýchlo ich nájde.

### Krátky popis

Marginalia je desktopová aplikácia na tvorbu a správu študijných poznámok vo formáte
Markdown. Jej cieľom je mať jedno miesto, kde si študent vie importovať dokumenty
(PDF a ďalšie formáty), rozobrať informácie do poznámok, usporiadať ich do priečinkov
a rýchlo ich nájsť. Poznámky sú obyčajné `.md` súbory, takže zostávajú čitateľné,
prenosné a ľahko zálohovateľné.

### Aktuálna funkcionalita

- strom priečinkov a poznámok s rozbaľovaním a zbaľovaním
- vytváranie poznámok a priečinkov (aj vo vybranom priečinku cez kontextové menu)
- premenovanie a mazanie poznámok a priečinkov (pravé tlačidlo myši)
- automatické ukladanie počas písania
- validácia názvov a ošetrenie chýb pri práci so súbormi
- automatické testy (pytest) pre validáciu názvov a kontrolu ciest

### Plánovaná funkcionalita

- import PDF (a neskôr ďalších formátov) a konverzia do Markdown poznámok
- zobrazenie Markdown formátovania v editore
- SQLite index: fulltextové vyhľadávanie v obsahu poznámok (FTS5)
- odkazy `[[poznámka]]` medzi poznámkami a spätné odkazy (backlinks)
- konfiguračný súbor

Do MVP nepatrí: import dokumentov, zobrazenie Markdownu, vyhľadávanie v obsahu,
odkazy medzi poznámkami.

### Použité technologické oblasti

1. **Skriptovanie a súbory** (implementované): `pathlib` a `shutil` slúžia na
   prácu s poznámkami ako s obyčajnými súbormi a priečinkami. Rekurzívne
   prechádzanie stromu a validácia názvov sú jadrom aplikácie, preto
   poznámky zostávajú čitateľné aj mimo programu a dajú sa zálohovať.
2. **Používateľské rozhranie** (implementované): PyQt6 + QML poskytuje
   desktopové okno so stromom poznámok a editorom. List model a signály
   so slotmi oddeľujú vzhľad (QML) od aplikačnej logiky (Python).
3. **Databázy** (plánované): SQLite index poznámok a odkazov s fulltextovým
   vyhľadávaním FTS5. Bez indexu by vyhľadávanie v obsahe a spätné odkazy
   (backlinks) vyžadovali pri každom dopyte prečítať všetky poznámky.
   Súbory zostávajú zdrojom pravdy, databáza je len znovu vytvoriteľný index.
4. **Iné Python knižnice** (plánované): konverzia PDF → Markdown
   (napr. PyMuPDF). Študijný materiál sa často nachádza v PDF a ručné
   prepisovanie je zdĺhavé, import ho prevedie do poznámok, ktoré možno
   ďalej upravovať a prepájať.

## Inštalácia a spustenie

Vyžaduje Python 3.10+. Na Windows môže byť pre Qt potrebný Visual C++ Redistributable.

    python -m venv .venv
    .venv\Scripts\activate          (Linux/macOS: source .venv/bin/activate)
    pip install -r requirements.txt
    python src/main.py

    Poznámky sa ukladajú do priečinka `notes/` vedľa `src/` (vytvorí sa automaticky).

### Testy

    python -m pytest

## Základné použitie

1. Tlačidlo vľavo hore vytvorí poznámku, tlačidlo s priečinkom vytvorí priečinok
   (názov sa zadáva v dialógovom okne).
2. Ľavý klik otvorí poznámku alebo rozbalí/zbalí priečinok. Pravý klik otvorí menu:
   vytvoriť poznámku alebo priečinok v priečinku, premenovať, zmazať.
3. Text sa píše do pravého panela a ukladá sa automaticky.
4. Pole vyhľadávania nájde poznámky a priečinky kdekoľvek v strome.

![Screenshot](docs/screenshot.png)

## Zdroje a použité nástroje

- Dokumentácia Qt for Python (PyQt6) a Qt Quick/QML: https://doc.qt.io
- Dokumentácia Pythonu (`pathlib`, `shutil`): https://docs.python.org
- Ikony: SVG Repo (licencia CC0)
- AI nástroj: Claude (Anthropic) - návrh architektúry (model + backend), pomoc
  s QML rozhraním a README.

