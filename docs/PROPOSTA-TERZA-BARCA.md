# Terza barca (voce 129.2): il prototipo da guidare (proposta, 2 gennaio 2027)

**Fermata 1: niente codice, aspetta il via di Ale.** Il gioco non si tocca: il prototipo è una pagina a parte in `sperimentale/voce-129/`.

## 1. In breve

- Uno skiff a due col gennaker: leggero, largo, tutti e due al trapezio. Si guida come le altre barche, ma deve **sentirsi diverso**, perché Deriva e Fiocco erano diventati troppo uguali (Ale, 31 dicembre).
- **Cosa provi subito:** una pagina con mare, vento e due boe. Niente rivali, lezioni o carriera.
- **Quattro cose che Deriva e Fiocco non hanno:**
  1. **Accelera e rallenta molto.** In poppa col gennaker va quasi al doppio della bolina.
  2. **In poppa si va a zig-zag:** dritti è lento (F284); si scende a 130-145° dal vento.
  3. **In poppa, raffica = poggia, calo = orza** (F285): chi orza in raffica si rovescia.
  4. **Le manovre costano care:** prima di girare si pensa.

## 2. Come si guida (timoniere; il prodiere lo fa il computer)

| Tasto | Cosa fa |
|---|---|
| frecce, W e S | timone e randa, come oggi |
| **D** | issa o ammaina il gennaker (D è già tenuto per questo, 30 dicembre) |
| E | annuncia virata o strambata, come sul Fiocco |

- **Prodiere del computer:** regola fiocco e gennaker, esce al trapezio, rientra in manovra.
- **Gennaker su stretto al vento:** la barca sbanda e si rovescia. Va ammainato prima della boa di sotto.
- Il ruolo di prodiere viene dopo, con la sua proposta.

## 3. Modello più semplice

- **Velocità:** le tabelle del secondo modello (`SECONDO-MODELLO.md`), non un conto nuovo. Errore medio sul 49er circa 7%.
- **Inerzia:** la barca raggiunge quella velocità col peso vero (125 kg più 150 di equipaggio, F277, F280).
- **Sbandamento:** spinta delle vele contro peso dei due al trapezio (F280, F281); oltre il limite si rovescia.
- **Raffiche e angolo di vento:** i conti del gioco di oggi.

**Ipotesi nostre, senza fonte:** secondi per issare (6) e per ammainare (8); secondi per rimettersi in velocità dopo una virata (10); resistenza sopra gli 11 nodi; correzione dello scafo (0,55). Nel prototipo saranno scritte sulla pagina.

## 4. Criteri (attese nostre, scritte prima di provare)

Semi 1-20 per scegliere, 101-120 per confermare, barca guidata da un pilota automatico.

| # | Cosa | Soglia |
|---|---|---|
| G1 | Velocità a regime nella pagina contro le tabelle, 6, 10 e 14 nodi, bolina e poppa | entro il 3% |
| G2 | Velocità utile contro le misure del 49er (F230, F287), stessi venti | scarto medio entro il 12%, nessuno oltre il 20% |
| G3 | Angolo migliore in poppa | fra 125° e 150° |
| G4 | Strambata col gennaker a 10 nodi: metri persi e tempo per tornare in velocità (F282: 8-10 m e 12 s) | 6-14 m, 9-16 s |
| G5 | Raffica del 30% in poppa a 12 nodi: chi poggia e chi orza | chi poggia si rovescia al più 1 volta su 20; chi orza almeno 10 su 20 |
| G6 | A 6 nodi tutte le virate e strambate del pilota riescono | almeno 19 su 20 |
| G7 | Diversa dal Fiocco: velocità in poppa divisa per quella di bolina, a 10 nodi | almeno 1,3, e più alta di quella del Fiocco |
| G8 | Gioco | `index.html` e `js/` non toccati |

G5 dice chi sbaglia e chi no: la differenza viene da F285, i numeri sono nostri.

## 5. Rischi

- **Le velocità non hanno passato tutte le prove** (tre criteri su cinque falliti, due di poco). Sopra i 15 nodi mancano le onde: il prototipo si ferma a 16 nodi.
- **Può risultare troppo difficile** con la tastiera. È la cosa da capire giocando, e il motivo per fare un prototipo.
- Le fonti sono quasi tutte sul 49er, guidato da professionisti.

## 6. Quanto si gioca prima di vedere la novità

Subito: la pagina parte al traverso. Poggi, premi D e il gennaker si apre.

## 7. Fonti

F179, F230, F277-F282, F284, F285, F287, F289 (`FONTI-PUBBLICHE.md`). Nel gioco nessun nome di classe o costruttore.
