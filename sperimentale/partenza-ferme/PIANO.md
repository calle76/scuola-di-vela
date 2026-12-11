# Barche ferme allo sparo (voce 114 A): diagnosi, 11 dic 2026

**Osservato** (giro 48784592179, gioco 1.4.23): con 5 rivali il 29,2% delle barche è sotto 1 nodo allo sparo; con 3 il 7,1%.
**Ipotesi:** chi deve partire controlla se c'è una barca entro 2 lunghezze dalla sua rotta di partenza e rimanda di mezzo secondo, **senza un massimo**, fino allo sparo (`js/regate.js`, 1.3.11); ferme una accanto all'altra, si aspettano a vicenda.
**Prove:** e1 nessun rinvio; e2 rinvio al più di RINVIO_MAX (4 s); e3 distanza dimezzata (1 lunghezza).
**Criteri scritti prima di misurare** (attese nostre; scelta su 61001-61600, conferma su 63001-64200): F1 ferme con 5 rivali non oltre 15%; F2 contatti prima del via non oltre +5%; F3 contatti da 0 a 15 s non oltre +10%; F4 partite entro 15 s non meno di oggi; F5 anticipate non oltre +3 punti; F6 zig-zag non oltre +5%. Se passa: regate intere, contatti non oltre +5%. È una diagnosi: niente entra senza una proposta e il via di Ale.
