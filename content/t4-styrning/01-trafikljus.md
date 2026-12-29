---
title: Styrning av trafikljus
---
<div class="bok-rad"><a class="bok bok-form" href="https://makecode.microbit.org/" target="_blank" rel="noopener"><span style="font-size:1.6rem">💻</span><span><b>Programmera i MakeCode</b><br>makecode.microbit.org</span></a></div>

## Uppgift

- Implementera och dokumentera styrning av trafikljus från färdigt program.
- **SE TILL ATT ÄNDRA RADIOGRUPP TILL EGET NUMMER**
- Ändra i koden och använd "input" "on shake" för att ändra vad som händer med ljusdioderna. Det gula ljuset ska blinka.
- Dokumentera vad ni gjort.
- Använd andra input och välj fritt vad som händer

## Styrning – insignal, bearbetning, utsignal

Ett trafikljus är ett **styrt system**. Det får en **insignal**, en datorkrets **bearbetar** den enligt ett program, och resultatet blir en **utsignal**:

| Insignal | Bearbetning | Utsignal |
|---|---|---|
| Någon trycker på knapp A eller B. Signalen skickas med radio till trafikljusets micro:bit. | Programmet kollar vilket nummer som kom och vilket ljus som lyser nu. | Lysdioderna på P0, P1 och P2 tänds och släcks i rätt ordning. |

Det här är **styrning**: systemet gör det programmet säger, men det kontrollerar inte själv om resultatet blev bra. Vid **reglering** mäter systemet hela tiden resultatet och justerar sig – till exempel ett element med termostat som slår av när rummet blivit varmt nog. Ett trafikljus som känner av hur många bilar som väntar och ändrar tiderna efter det skulle vara reglering.

![Två micro:bit styr ett trafikljus via radio](../img/tek_trafikljus.svg)

## Så fungerar programmet

Alla micro:bit i gruppen kör **samma program**. Den som trycker på en knapp skickar ett nummer med radio, och alla micro:bit i samma radiogrupp tar emot det.

- **Vid start:** radiogruppen ställs in. Variablerna `number` och `rod` (röd) sätts till 1, och det röda ljuset (P2) tänds.
- **Knapp A:** skickar talet **0** – trafikljuset ska bli grönt.
- **Knapp B:** skickar talet **1** – trafikljuset ska bli rött.
- **När radio tas emot:** det mottagna talet sparas i `number`.
- **För alltid:** programmet kollar hela tiden `number` och `rod`:
  - Är `number` = 1 och ljuset grönt (`rod` = 0): grönt släcks, gult lyser i 1 sekund, sedan tänds rött.
  - Är `number` = 0 och ljuset rött (`rod` = 1): gult tänds tillsammans med rött i 1 sekund, sedan släcks rött och gult och grönt tänds.

Variabeln `rod` håller reda på om ljuset just nu är rött (1) eller grönt (0), så att bytet bara görs en gång.

## Programmet

Öppna [MakeCode](https://makecode.microbit.org/), skapa ett nytt projekt och välj **JavaScript** överst. Klistra in koden och byt tillbaka till **Block** – då ser du programmet som block.

```js
let number = 1
let rod = 1
radio.setGroup(1)          // ÄNDRA till er egen grupp, t.ex. 17
pins.digitalWritePin(DigitalPin.P2, 1)   // röd
pins.digitalWritePin(DigitalPin.P1, 0)   // gul
pins.digitalWritePin(DigitalPin.P0, 0)   // grön

input.onButtonPressed(Button.A, function () {
    radio.sendNumber(0)    // grönt
})
input.onButtonPressed(Button.B, function () {
    radio.sendNumber(1)    // rött
})
radio.onReceivedNumber(function (receivedNumber) {
    number = receivedNumber
})

basic.forever(function () {
    if (number == 1) {
        if (rod == 0) {
            pins.digitalWritePin(DigitalPin.P0, 0)
            pins.digitalWritePin(DigitalPin.P1, 1)
            basic.pause(1000)
            pins.digitalWritePin(DigitalPin.P1, 0)
            pins.digitalWritePin(DigitalPin.P2, 1)
            rod = 1
        }
    } else if (number == 0) {
        if (rod == 1) {
            pins.digitalWritePin(DigitalPin.P1, 1)
            basic.pause(1000)
            pins.digitalWritePin(DigitalPin.P2, 0)
            pins.digitalWritePin(DigitalPin.P1, 0)
            pins.digitalWritePin(DigitalPin.P0, 1)
            rod = 0
        }
    }
})
```

## Tips för uppgiften

- **Radiogrupp:** alla i klassen som har samma grupp styr varandras trafikljus. Välj ett eget nummer (0–255) och skriv in det i `radio.setGroup`.
- **"on shake":** blocket heter **vid skakning** (Input → *när skakas*). Låt det till exempel skicka ett nytt tal, t.ex. 2, och lägg till ett nytt fall i *för alltid* där den gula lampan blinkar: tänd, pausa, släck, pausa.
- **Andra insignaler:** knapp A+B, ljusnivå, temperatur, lutning eller att man rör vid logotypen. Bestäm själv vad som ska hända.

## Dokumentera

Beskriv i er dokumentation:

- vilka insignaler och utsignaler ni använde
- hur programmet fungerar steg för steg (gärna med en skärmbild av blocken)
- vad ni ändrade och varför
- vad som fungerade och vad ni skulle göra annorlunda
