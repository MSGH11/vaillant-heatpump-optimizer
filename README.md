# Vaillant HeatPump Optimizer

Experimentele, read-only Home Assistant-integratie voor monitoring en een schaduwregeling (dry-run) van een Vaillant aroTHERM Plus op basis van bestaande MyVaillant-entiteiten.

## Versie 0.2.0

- Leest geselecteerde Home Assistant-entiteiten iedere 60 seconden uit.
- Toont de bronwaarden als aparte sensoren.
- Berekent het verschil tussen actuele aanvoertemperatuur en het aanvoersetpoint.
- Berekent een eenvoudige trend van de aanvoertemperatuur.
- Berekent een **gesimuleerd** minimum-aanvoertemperatuurvoorstel.
- Toont de status en reden van de simulatieregeling.

## Simulatieregeling

- Startvoorstel: 25 °C zodra de warmtepomp/circuitstatus als actief wordt herkend.
- Bovengrens: 43 °C.
- Verhoging: maximaal 1 °C per 10 minuten, alleen als de gemeten aanvoer onder het voorstel blijft en de gemeten temperatuurtrend vrijwel vlak of dalend is.
- Als de aanvoer binnen 0,5 °C van het voorstel ligt en de trend rustig is (maximaal 0,10 °C/min in absolute waarde), houdt de simulatie het voorstel vast.
- In standby wordt niet opgehoogd.

Dit is een eerste conservatieve proeflogica, geen gevalideerde regelaar. Hij gebruikt geen kamertemperatuur. De statuswaarden van circuit en energiemanager bepalen mede of er een warmtevraag actief is; controleer die interpretatie in jouw installatie.

## Veiligheid

**DRY-RUN / READ-ONLY.** De integratie roept geen service aan en schrijft geen waarde naar de Vaillant-entiteiten. De bestaande minimum-aanvoertemperatuurinstelling wordt alleen uitgelezen. Het gesimuleerde voorstel is uitsluitend een sensorwaarde.

De simulatie bewaart haar tijdelijke regelstatus in het geheugen. Bij een herstart van Home Assistant begint de simulatie opnieuw. Laat deze versie eerst tijdens meerdere verwarmingscycli meelopen en vergelijk het voorstel met het werkelijke gedrag voordat er ooit een schrijfregeling wordt overwogen.

## Installatie via HACS

1. Open HACS → Integraties.
2. Open het menu rechtsboven → Aangepaste repositories.
3. Voeg `https://github.com/MSGH11/vaillant-heatpump-optimizer` toe als categorie **Integration**.
4. Zoek **Vaillant HeatPump Optimizer** en installeer of werk bij.
5. Herstart Home Assistant.

Daarna vind je de nieuwe sensoren bij de integratie-entiteiten:
- Simulatie doel minimum aanvoertemperatuur
- Optimizer simulatiestatus
- Optimizer toelichting

Repository: https://github.com/MSGH11/vaillant-heatpump-optimizer
