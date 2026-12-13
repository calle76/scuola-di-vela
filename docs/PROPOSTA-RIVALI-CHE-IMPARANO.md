# Proposta: rivali che imparano dai propri errori

*2 dicembre 2026. Prima stesura di Claude Chat (domanda di Ale: «è possibile che il salvataggio delle carriere e dei personaggi faccia correggere gli errori ai rivali e li faccia diventare più bravi?»), riscritta in Claude Code dopo la discussione con Ale lo stesso giorno. **Ale ha dato il via all'impostazione** (le tre bravure per fase dentro la voce 82); il codice segue l'ordine sotto, con le due fermate di ogni voce.*

Etichette: **[deciso]** via di Ale, **[proposta]** consiglio di Claude, **[aperto]** da decidere.

## 1. L'idea

- Oggi un rivale è fatto di doti e carattere fissi: chi parte presto lo fa per sempre allo stesso modo.
- L'idea di Ale: gli errori veri (contatti con colpa, partenze anticipate, giri alla boa mancati) lasciano traccia, e andando avanti nella carriera il rivale li corregge da solo. Così si corregge meno nel codice (ci si può accontentare di un rivale imperfetto all'inizio) e si vede il rivale diventare più forte, come già previsto dalla voce 82.

## 2. Il confine: cosa si impara e cosa si corregge nel codice **[deciso]**

- **La logica si sistema nel codice, i margini si imparano.** Un errore di struttura non si impara: la Viola che nella regata di Lucio del 1° dic (23:22) cede a qualcuno per 90 dei 180 secondi prima del via, o gli zig-zag, sono difetti della guida (voci 114 A e 114). Un margine sbagliato invece è un numero: quanto lontano dalla linea, quanto prima cedere, quanto tenere una decisione.
- Il rivale di prima stagione può essere imperfetto, ma con errori plausibili (che farebbe anche un principiante vero).

## 3. Il modello: tre bravure per fase dentro la voce 82 **[deciso]**

La carriera prevede già (`CARRIERA.md` §7 (prima §3 e §6), `PROPOSTA-RIVALI-CHE-CRESCONO.md`): bravura `c` 0-100 per barca (ogni parametro di guida è la media pesata fra il principiante, 0, e l'esperto, 100), tetto personale, crescita a fine stagione sempre più piano vicino al tetto, ricambio, circuiti (i primi 3 dello zonale salgono, gli ultimi 3 del nazionale scendono).

L'apprendimento ci entra senza un sistema nuovo:
- **Tre `c` invece di una:** partenza, boe, navigazione (le fasi della guida spezzata, voci 114 A e 114).
- **La crescita della stagione resta quella della 82, cambia solo dove va:** soprattutto alla fase in cui il rivale ha sbagliato di più. La crescita totale è la stessa, quindi tetto, salite, retrocessioni e le simulazioni S1-S6 della 82 restano valide.
- **Un tetto solo**, quello della 82 (non uno per fase).
- **Si cambia solo a fine stagione, mai durante la regata.**
- **Solo dai propri errori** (contatti con colpa sua, non quelli subiti), non da come gioca chi gioca.
- La storia diventa leggibile: «la Viola partiva sempre presto, è scesa allo zonale, ha imparato ed è risalita».

| Errore (contatore) | Fase | Cosa si sposta verso l'esperto |
| --- | --- | --- |
| partenza anticipata | partenza | margine dalla linea negli ultimi secondi |
| contatto con colpa prima del via | partenza | spazio dalle barche vicine |
| contatto con colpa dopo il via | navigazione | cede un po' prima |
| zig-zag («ci ripensa» 3 volte in 10 s) | navigazione | tiene più a lungo la decisione |
| giro alla boa mancato o colpa alla boa | boe | cede qualche secondo in più |

I nomi dei parametri si fissano nella 114 A e nella 114: **ogni costante nuova nasce coi due estremi, principiante ed esperto** [deciso].

## 4. Limiti, detti chiari

1. **Si impara solo dalle regate corse in acqua.** I rivali delle altre batterie corrono «a numeri», senza errori registrati: per loro la crescita resta uguale su tutte le fasi, come nella 82.
2. **I numeri sono piccoli:** 4 regate a tappa, pochi errori a regata per rivale; la registrazione dei contatori (§6, passo 1) dice se bastano.
3. **Sopra 50 la bravura quasi non si sente** (misure del 24 nov: da 0 a 100 solo il 4,6-5,5% del tempo d'arrivo, a 50 già il 74-94% del guadagno). Era la velocità: gli errori si vedono di più, ma va rimisurato coi parametri di fase.
4. **La giuria deve dare la colpa giusta**, se no il rivale impara la lezione sbagliata: viene prima la fase 1 del piano.
5. Lo stato dei rivali sta nel salvataggio del browser: chi lo cancella li fa ripartire da capo. La stagione con un amico usa rivali dal codice e non cambia.
6. I collaudi a semi fissi si fanno con lo stato dei rivali azzerato.

## 5. Criteri (soglie = attese nostre, scritte prima)

- **K1 gli errori calano:** in una carriera simulata col banco, gli errori della fase più sbagliata per 100 scene alla stagione 10 ≤ 60% della stagione 1.
- **K1b si vede presto:** già dopo 2 stagioni almeno un errore tipico del rivale cala di almeno il 25% (Ale e Lucio giocheranno 2-3 stagioni, non 10).
- **K2 non oscilla:** nessun parametro torna indietro più di una volta in 10 stagioni senza errori nuovi.
- **K3 non diventa imbattibile:** un rivale con tetto 30 non raggiunge la posizione media di uno con tetto 60.
- **K4 l'impronta resta uguale:** con le tre `c` uguali alla `c` di oggi il gioco è identico al bit.
- **K5 la scena si rifà:** a stato salvato uguale e stesso seme, regata identica.

## 6. Ordine **[deciso]**

1. **Giuria giusta** (fase 1: voci 139, 138, 140): niente dipende da altro.
2. **114 A** con ogni costante a due estremi; da qui si **registrano i contatori** degli errori, senza effetto in acqua (lo storico di `js/regate.js`, `stoAgg`, oggi conta solo i contatti totali, senza colpa né fase, e niente partenze anticipate).
3. **Voce 82 riscritta** su `CARRIERA.md` con le tre `c` e la crescita guidata dagli errori.

## 7. Aperto

- **Partenze anticipate dentro la 114 A?** La proposta 114 A le lascia «invariate» e in `STATO.md` erano fra le cose lasciate così; ma nelle tre regate del torneo del 1° e 2 dic (due di Lucio, una di Ale) sono 7 partenze dei rivali su 12 (tutte a 0,01-0,02 s dallo sparo; limite di `collaudo_partenze` per i principianti 30%; F147 1-3% nelle classifiche vere, che contano solo chi non è tornato). Tre regate sono poche: si rimisura col banco F6L prima di decidere.
- Cosa vede chi gioca: una riga nella scheda («ha imparato a non partire presto») e una frase del Coach a fine stagione (voce 141).
- Livelli: Deriva per ora, la stessa struttura si riusa per Fiocco e oltre.

## 8. Cosa non si fa

- Apprendimento automatico vero dentro il gioco: sproporzionato per un gioco senza server, poco leggibile, difficile da collaudare.

## Rimandi

`CARRIERA.md` §7 (prima §3 e §6) · `PROPOSTA-RIVALI-CHE-CRESCONO.md` · `PROPOSTA-VOCE-114A.md` · `PROPOSTA-STORICO-RIVALI.md` · `PROPOSTA-BANCO-PRECEDENZE.md` · voci 74, 82, 114, 114 A, 139-141 di `DA-FARE.md`.
