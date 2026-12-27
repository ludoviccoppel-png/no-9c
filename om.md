## Vem står bakom sidan?

Webbplatsen är en egen sammanställning av undervisningen i NO och teknik för klasserna 9C, 8D och 7B. Texterna bygger på lärarens anteckningar i OneNote och på Skolverkets kursplaner (Lgr22). Läroboksmaterial, nationella prov och förlagens arbetsblad publiceras inte här – i stället finns sidhänvisningar och länkar.

## Bilder, animeringar och filmer

**Bilder och animeringar på webbplatsen är genererade med AI, om inget annat anges.** Bilder från läroböcker och andra webbplatser används inte. Egna fotografier märks som egna.

En del filmer är lärarens egna och ligger på YouTube. Andra filmer kommer från till exempel Begreppa, Studi och Binogi.

## Sparas något på din dator?

Webbplatsen använder **inga cookies** och ingen statistik eller spårning. Inget du gör här skickas till någon server, och ingenting kopplas till ditt namn.

Däremot sparas några små uppgifter i din webbläsare med tekniken **localStorage**, för att de funktioner du själv använder ska komma ihåg dina val:

| Vad | Varför |
|---|---|
| Valt ämne och klass | så att menyn visar rätt ämne nästa gång |
| Kryss i checklistor (t.ex. *Prov kemi åk 9*) | så att dina kryss finns kvar när du kommer tillbaka |
| Uppläsningens hastighet och röst (*Lyssna*) | så att du slipper ställa in dem varje gång |
| Lärarens redigeringsläge | visar redigeringsknappar för läraren |

Uppgifterna finns bara i den webbläsare du använder och kan inte läsas av läraren, skolan eller någon annan. De följer inte med till en annan dator. Eftersom de bara sparas för att du själv har valt en funktion behövs inget samtycke (9 kap. 28 § lagen om elektronisk kommunikation).

<div class="chk-bar" style="margin-top:1rem"><button type="button" class="chk-reset" id="clear-ls">Rensa allt som webbplatsen har sparat i den här webbläsaren</button><span class="chk-note" id="clear-msg"></span></div>
<script>
document.getElementById('clear-ls').addEventListener('click',function(){
  if(!confirm('Ta bort alla kryss och inställningar som den här webbplatsen har sparat i webbläsaren?'))return;
  var n=0;try{Object.keys(localStorage).forEach(function(k){if(/^(chk:|no9c-|lu-)/.test(k)){localStorage.removeItem(k);n++}})}catch(e){}
  document.getElementById('clear-msg').textContent='Klart – '+n+' sparade uppgifter togs bort.';
});
</script>

Du kan också rensa via webbläsarens inställningar (rensa webbplatsdata).

## Filmer och länkar

Filmer från YouTube laddas först när du klickar på dem. Länkar till Begreppa, Studi, Binogi, NE, Ugglans NO med flera öppnas i en ny flik – då gäller de webbplatsernas egna regler.

## Webbhotell

Sidan ligger på GitHub Pages. Som för alla webbplatser tar webbhotellet emot tekniska uppgifter, till exempel IP-adress, när sidan laddas.
