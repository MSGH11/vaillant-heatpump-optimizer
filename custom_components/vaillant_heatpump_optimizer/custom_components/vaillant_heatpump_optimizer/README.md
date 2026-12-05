# Vaillant HeatPump Optimizer

Experimentele Home Assistant-integratie voor het monitoren van een Vaillant aroTHERM Plus via MyVaillant.

## Functies

- Uitlezen van Vaillant-sensoren
- Update-interval van 60 seconden
- Berekening van het verschil tussen aanvoertemperatuur en setpoint
- Berekening van de aanvoertemperatuurtrend
- Monitoring van tapwatertemperatuur
- Volledig read-only

## Installatie via HACS

1. Open HACS in Home Assistant.
2. Ga naar Integraties.
3. Open het menu rechtsboven.
4. Kies Aangepaste repositories.
5. Voeg deze URL toe:

   https://github.com/MSGH11/vaillant-heatpump-optimizer

6. Kies als categorie Integration.
7. Klik op Toevoegen.
8. Zoek naar Vaillant HeatPump Optimizer.
9. Installeer de integratie.
10. Herstart Home Assistant.
11. Voeg de integratie toe via Instellingen > Apparaten en diensten.

## Veiligheid

Deze eerste versie leest uitsluitend gegevens uit. Er worden geen instellingen van de warmtepomp gewijzigd.

## Status

Experimentele versie 0.1.0.
