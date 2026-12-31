---
title: Elektriska kretsar och kopplingsscheman
---
<div class="bok-rad"><a class="bok bok-form" href="../pdf/skriv-i-hafte-elektriska-kretsar.pdf" target="_blank" rel="noopener"><span style="font-size:1.6rem">📘</span><span><b>Skriv-i-häfte</b><br>elektriska kretsar</span></a><a class="bok bok-form" href="https://inlasta.ilteducation.se/books/K9CJAz5fIGMXH6TKF8hgp" target="_blank" rel="noopener"><span style="font-size:1.6rem">🎧</span><span><b>Lyssna på boken</b><br>Titano Fysik – Inläsningstjänst</span></a><a class="bok bok-form bok-film" href="https://app.studi.se/l/serie-och-parallellkoppling" target="_blank" rel="noopener"><span style="font-size:1.6rem">🎬</span><span><b>Film: Serie- och parallellkoppling</b><br>Studi</span></a></div>

Om man ska bygga någon elektrisk apparat behöver man ett **kopplingsschema** som visar hur ledningarna ska dras. I ett kopplingsschema använder man symboler.

![Symboler i kopplingsscheman](img/fys_kretssymboler.svg)

- Är strömbrytaren **öppen** är kretsen **bruten** – lampan lyser inte.
- Är strömbrytaren stängd är kretsen **sluten** – lampan lyser.
- Om en ledning kopplas direkt förbi en lampa blir lampan **kortsluten** och slocknar. Strömmen går den enklaste vägen förbi lampan.

Strömriktningen visar man med pilar, från plus till minus. Notera att man ritar strömmen i motsatt riktning mot elektronernas. Elektronerna är negativt laddade och går från minus- till pluspolen. När man började laborera med elektricitet var elektronerna inte upptäckta, och man valde (av misstag) den andra riktningen.

Ett **motstånd** (resistor) ritas som en rektangel. Vi använder den också för att rita elektriska apparater med en viss resistans.

## Serie- och parallellkoppling av lampor

![Seriekoppling och parallellkoppling av lampor](img/fys_serie_parallell.svg)

- **Parallellkoppling:** batteriet pressar fram ström i alla ledningarna. Alla lamporna lyser starkt. Om man skruvar ur en lampa fortsätter de andra att lysa – deras kretsar är inte brutna.
- **Seriekoppling:** om en lampa skruvas ur slocknar de andra också. Hela kretsen är bruten.


### Så kopplar du på riktigt

<img src="../img/fys_verklig_serie.svg" alt="Två lampor i serie: batteriets plus till första lampan, vidare till andra lampan och tillbaka till minus" style="max-width:640px">

<img src="../img/fys_verklig_parallell.svg" alt="Två lampor parallellt: båda lampornas ena sida kopplas till plus och andra sida till minus" style="max-width:640px">

I seriekopplingen lyser lamporna svagare än i parallellkopplingen.

## Serie- och parallellkoppling av batterier

- **Seriekopplade batterier** ger högre spänning: två batterier på 1,5 V ger 3 V.
- **Parallellkopplade batterier** ger samma spänning som ett batteri, men håller längre.


### Så kopplar du på riktigt

<img src="../img/fys_verklig_batterier_serie.svg" alt="Två batterier i serie med en lampa: minuspolen på det första kopplas till pluspolen på det andra" style="max-width:640px">

<img src="../img/fys_verklig_batterier_parallell.svg" alt="Två batterier parallellt med en lampa: plus till plus och minus till minus" style="max-width:640px">

## Mätning av spänning och ström

- **Strömstyrka** (ibland säger man bara ström) mäts med en **amperemeter** och anges i ampere (A). Amperemetern kopplas **i serie** – strömmen behöver gå igenom mätaren.
- **Spänning** mäts med en **voltmeter** och anges i volt (V). Voltmetern kopplas **parallellt** – man vill mäta skillnaden mellan två punkter.

## Räkna med Ohms lag (C–A)

**U = R · I**

**Exempel 1:** ett motstånd på 20 Ω kopplas till 6 V. Strömmen blir I = U / R = 6 / 20 = **0,3 A**.

**Exempel 2:** en lampa drar 0,5 A när spänningen är 12 V. Resistansen är R = U / I = 12 / 0,5 = **24 Ω**.

**Seriekopplade motstånd:** resistanserna läggs ihop. 10 Ω och 20 Ω i serie ger 30 Ω.

**Parallellkopplade motstånd:** den sammanlagda resistansen blir *mindre* än det minsta motståndet, eftersom strömmen får fler vägar. Två lika motstånd på 10 Ω parallellt ger 5 Ω.

## Resonera om kretsar

Alla lampor är likadana. Fundera själv först – rita gärna strömmens väg med en penna. Klicka sedan på pilen för att se förklaringen och en animering av strömmen – ju snabbare prickarna rör sig, desto större ström.

**Uppgift 1**

<img src="../img/fys_krets_u1.svg" alt="Lampa A är seriekopplad med tre parallellkopplade lampor B, C och D" style="max-width:400px">

<details><summary>Vilken lampa lyser starkast? Vad händer med lampa A om man skruvar ur lampa D?</summary><img src="../img/fys_krets_u1_anim.svg" alt="Animering: strömmen genom lampa A delar sig mellan B, C och D" style="max-width:400px;display:block;margin:.4rem 0 .6rem">Lampa A lyser starkast. All ström går genom A och delar sig sedan mellan B, C och D, som lyser lika starkt men svagare. Skruvar man ur D blir det en väg färre för elektronerna, så resistansen ökar och strömmen blir mindre. <b>Lampa A lyser svagare.</b> B och C får lite mer var av strömmen och lyser lite starkare än förut.</details>

**Uppgift 2**

<img src="../img/fys_krets_u2.svg" alt="Lampa A och B seriekopplade i en gren, lampa C ensam i en annan gren" style="max-width:400px">

<details><summary>Vilken eller vilka lampor lyser starkast? Vad händer med A och B om lampa C går sönder?</summary><img src="../img/fys_krets_u2_anim.svg" alt="Animering: mer ström genom lampa C än genom A och B" style="max-width:400px;display:block;margin:.4rem 0 .6rem">Lampa C lyser starkast. Den har hela batteriets spänning för sig själv. A och B delar på spänningen, får mindre ström och lyser svagare – men lika starkt som varandra. Grenarna är parallellkopplade, så om C går sönder <b>påverkas inte A och B</b> – de lyser precis som förut.</details>

**Uppgift 3**

<img src="../img/fys_krets_u3.svg" alt="Lampa A och B parallellkopplade, strömbrytare S i lampa B:s gren" style="max-width:400px">

<details><summary>Strömbrytaren S är öppen. Vilka lampor lyser? Vad händer när man stänger S?</summary><img src="../img/fys_krets_u3_anim.svg" alt="Animering: strömbrytaren stängd, lika stor ström genom A och B" style="max-width:400px;display:block;margin:.4rem 0 .6rem">När S är öppen lyser bara A – B:s gren är bruten. När S stängs tänds B, och A <b>lyser lika starkt som förut</b>, eftersom båda lamporna har batteriets hela spänning. Men det går dubbelt så mycket ström från batteriet, så batteriet tar slut fortare.</details>

**Uppgift 4**

<img src="../img/fys_krets_u4.svg" alt="Strömbrytare S i huvudledningen, lampa A och B parallellkopplade" style="max-width:400px">

<details><summary>Vad händer med lamporna när strömbrytaren S öppnas? Varför?</summary><img src="../img/fys_krets_u4_anim.svg" alt="Animering: all ström går genom strömbrytaren" style="max-width:400px;display:block;margin:.4rem 0 .6rem">Båda lamporna slocknar. S sitter i ledningen som all ström måste gå genom – innan strömmen delar sig till A och B. När S öppnas finns ingen sluten krets kvar. (Jämför med uppgift 3, där strömbrytaren bara satt i den ena grenen.)</details>

**Uppgift 5**

<img src="../img/fys_krets_u5.svg" alt="Lampa A och B seriekopplade, en extra ledning kopplad förbi lampa B" style="max-width:400px">

<details><summary>En extra ledning kopplas förbi lampa B, som på bilden. Vad händer med lampa A och lampa B? Vad kallas det?</summary><img src="../img/fys_krets_u5_anim.svg" alt="Animering: strömmen tar vägen förbi lampa B" style="max-width:400px;display:block;margin:.4rem 0 .6rem">Elektronerna tar den lättaste vägen – genom ledningen, som nästan inte har någon resistans. <b>Lampa B slocknar</b>, eftersom nästan ingen ström går genom den. Resistansen i kretsen blir mindre, så strömmen ökar och <b>lampa A lyser starkare</b>. Det kallas att B är <b>kortsluten</b>. Kortsluter man hela batteriet blir strömmen så stor att ledningarna blir heta.</details>

