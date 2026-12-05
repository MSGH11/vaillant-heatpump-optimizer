# Vaillant HeatPump Optimizer

Experimentele, read-only Home Assistant-integratie voor het monitoren van een Vaillant aroTHERM Plus via bestaande MyVaillant-entiteiten.

## Functies in versie 0.1.0

- Leest geselecteerde Home Assistant-entiteiten iedere 60 seconden uit.
- Toont de bronwaarden als aparte sensoren.
- Berekent het verschil tussen actuele aanvoertemperatuur en het aanvoersetpoint.
- Berekent een eenvoudige trend van de aanvoertemperatuur.
- Wijzigt geen instellingen van de warmtepomp.

## Installatie via HACS

1. Open HACS en ga naar **Integraties**.
2. Open het menu rechtsboven en kies **Aangepaste repositories**.
3. Voeg `https://github.com/MSGH11/vaillant-heatpump-optimizer` toe als categorie **Integration**.
4. Zoek naar **Vaillant HeatPump Optimizer** en installeer deze.
5. Herstart Home Assistant.
6. Ga naar **Instellingen → Apparaten en diensten → Integratie toevoegen** en zoek op **Vaillant HeatPump Optimizer**.
7. Selecteer de entiteiten die je wilt uitlezen.

## Belangrijk

Dit is een experimentele eerste versie. De integratie is uitsluitend bedoeld voor monitoring en diagnostiek. Er wordt geen setpoint of andere warmtepompinstelling aangepast. De berekende trend is een eenvoudige diagnostische waarde en geen voorspelling of bewezen optimalisatie.

## Ontwikkeling

Repository: https://github.com/MSGH11/vaillant-heatpump-optimizer
