#!/usr/bin/env bash
# Lancia tutti i collaudi e stampa un rapporto, una riga per collaudo. Non installa niente.
# Uso:
#   tests/lancia_tutti.sh                  # tutti i collaudi
#   tests/lancia_tutti.sh --veloce         # salta i collaudi più lunghi (vedi docs/COLLAUDI.md)
#   tests/lancia_tutti.sh --dry-run        # stampa solo l'elenco con i comandi, senza lanciare niente
#   tests/lancia_tutti.sh --solo pulsanti  # lancia solo i collaudi il cui nome contiene "pulsanti"
#   tests/lancia_tutti.sh --parallelo 3    # fino a 3 collaudi insieme (default: 1, sequenziale)
#   tests/lancia_tutti.sh --parte 2/4      # solo il pezzo 2 di 4 (per GitHub Actions, docs/PROPOSTA-COLLAUDI-SU-GITHUB.md):
#                                          # i lunghi si distribuiscono a turno fra i pezzi, poi gli altri; i 4 pezzi insieme = tutti
#
# Fallimenti noti (1 novembre 2026): un collaudo che fallisce esattamente come scritto in tests/fallimenti_noti.txt
# va fra i NOTI e non fa uscire con 1; le misure di tempo segnate lì, solo su GitHub, vanno in DA CONTROLLARE.
#
# L'uscita completa di ogni collaudo viene salvata in tests/output/lancia_tutti/<data-ora>/<nome>.txt
# (cartella ignorata da git). Il riepilogo finale la richiama per i FALLITI (ultime 15 righe) e per i
# DA CONTROLLARE (ultime 4 righe, i numeri da confrontare a mano con docs/COLLAUDI.md).
set -uo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENV_PY="$REPO/.venv-collaudi/bin/python"

VELOCE=0
DRY_RUN=0
SOLO=""
MAXJOBS=1
PARTE=""
while [ $# -gt 0 ]; do
    case "$1" in
        --veloce) VELOCE=1; shift ;;
        --dry-run) DRY_RUN=1; shift ;;
        --solo)
            SOLO="${2:-}"
            [ -z "$SOLO" ] && { echo "--solo richiede un testo da cercare nel nome" >&2; exit 2; }
            shift 2 ;;
        --parallelo)
            MAXJOBS="${2:-}"
            [[ "$MAXJOBS" =~ ^[0-9]+$ ]] && [ "$MAXJOBS" -ge 1 ] || { echo "--parallelo richiede un numero intero >= 1" >&2; exit 2; }
            shift 2 ;;
        --parte)
            PARTE="${2:-}"
            [[ "$PARTE" =~ ^([0-9]+)/([0-9]+)$ ]] && [ "${BASH_REMATCH[1]}" -ge 1 ] && [ "${BASH_REMATCH[1]}" -le "${BASH_REMATCH[2]}" ] \
                || { echo "--parte richiede K/N con 1 <= K <= N, per esempio 2/4" >&2; exit 2; }
            shift 2 ;;
        *) echo "opzione non riconosciuta: $1" >&2; exit 2 ;;
    esac
done

HAVE_VENV=1
if [ ! -x "$VENV_PY" ]; then
    HAVE_VENV=0
    echo "venv dei collaudi non trovato: lancia prima tests/prepara_ambiente.sh (i collaudi Python saranno saltati)"
fi
BROWSER_NOME="${BROWSER:-chromium}"
NOTI_PY="$VENV_PY"; [ -x "$NOTI_PY" ] || NOTI_PY=python3
ORA_PASSA=()
HAVE_NODE=1
if ! command -v node >/dev/null 2>&1; then
    HAVE_NODE=0
    echo "node non installato: i collaudi della fisica (polare.js, raffiche_e_virate.js) saranno saltati"
fi

# Campi: nome | runtime (py/node) | esito (chiaro/ambiguo) | lungo (0/1) | lucchetto | script e argomenti relativi a tests/
# "chiaro": lo script esce con 1 se e solo se qualcosa non va, quindi OK/FALLITO viene dal codice di uscita.
# "ambiguo": lo script non distingue un esito riuscito da uno da controllare a mano (nessun sys.exit legato al risultato);
#            un codice di uscita diverso da 0 qui vuol dire comunque un errore vero (per esempio uno schianto di Playwright).
# "lucchetto": collaudi con lo stesso lucchetto (non vuoto) non girano mai insieme in --parallelo, perché condividono un
#              file di uscita o un'altra risorsa (vedi docs/COLLAUDI.md).
TESTS=(
    "polare.js|node|chiaro|0||fisica/confronta.js polare.js"
    "raffiche_e_virate.js|node|chiaro|0||fisica/confronta.js raffiche_e_virate.js"
    "impronta1b.js|node|chiaro|0||fisica/impronta1b.js"
    "virata_poco_vento.js (i rivali virano anche con 2-3 nodi, voce 222, 1.4.83)|node|chiaro|0||fisica/virata_poco_vento.js"
    "giri_poco_vento.js (i rivali finiscono i giri di penalità anche con 2-3 nodi, voce 222, 1.4.84)|node|chiaro|0||fisica/giri_poco_vento.js"
    "collaudo_schermate.py|py|chiaro|0||collaudo_schermate.py"
    "collaudo_riquadro_regata.py|py|chiaro|0||collaudo_riquadro_regata.py"
    "collaudo_moto_mare.py|py|chiaro|0||collaudo_moto_mare.py"
    "collaudo_timone2.py|py|chiaro|0||collaudo_timone2.py"
    "collaudo_boma2.py|py|chiaro|0||collaudo_boma2.py"
    "collaudo_salti2.py|py|chiaro|0||collaudo_salti2.py"
    "collaudo_contatto_vero.py|py|chiaro|0||collaudo_contatto_vero.py"
    "collaudo_moviola.py (8 regate)|py|chiaro|0||collaudo_moviola.py 8"
    "collaudo_frecce_moviola.py (6 regate)|py|chiaro|0||collaudo_frecce_moviola.py 6"
    "collaudo_moviola_vento.py (10 regate)|py|chiaro|0||collaudo_moviola_vento.py 10"
    "collaudo_momenti.py guardia (40 regate)|py|chiaro|0||collaudo_momenti.py 9001 9040"
    "collaudo_momenti.py conferma (120 regate)|py|chiaro|0||collaudo_momenti.py 9081 9200"
    "collaudo_registrazione.py (8 regate)|py|chiaro|0||collaudo_registrazione.py 8"
    "collaudo_giri.py (12 prove)|py|chiaro|0||collaudo_giri.py 12"
    "collaudo_boa.py (12 prove)|py|chiaro|0||collaudo_boa.py 12"
    "collaudo_segnali.py|py|chiaro|0||collaudo_segnali.py"
    "collaudo_riquadro_bandiere.py|py|chiaro|0||collaudo_riquadro_bandiere.py"
    "collaudo_boma_poppa.py|py|chiaro|0||collaudo_boma_poppa.py tutto 101-120"
    "collaudo_scotta_automatica.py|py|chiaro|0||collaudo_scotta_automatica.py 101-120"
    "collaudo_cambia_vento.py|py|chiaro|0||collaudo_cambia_vento.py"
    "collaudo_regola21.py (12 prove)|py|chiaro|0||collaudo_regola21.py 12"
    "collaudo_giri_avversari.py (300 regate)|py|chiaro|0||collaudo_giri_avversari.py 300"   # 27 nov 2026 (voce 92): da 120 a 300 regate, perché dalla 1.3.56 (4B) i rivali si toccano meno e G4 aveva 5 casi su 10 richiesti
    "collaudo_regole.py|py|chiaro|0||collaudo_regole.py"
    "collaudo_semaforo.py|py|chiaro|0||collaudo_semaforo.py"
    "collaudo_torneo.py (veloce)|py|chiaro|0||collaudo_torneo.py --veloce"
    "collaudo_torneo.py (misura)|py|chiaro|1||collaudo_torneo.py"
    "collaudo_torneo.py (veloce, regate lunghe)|py|chiaro|0||collaudo_torneo.py --veloce --lungo"
    "collaudo_stagione.py (regate lunghe)|py|chiaro|0||collaudo_stagione.py --lungo"
    "collaudo_cono.py|py|chiaro|0||collaudo_cono.py"
    "collaudo_guardiano_avversari.py|py|chiaro|1||collaudo_guardiano_avversari.py"
    "collaudo_rotta_leggibile.py|py|chiaro|0||collaudo_rotta_leggibile.py --semi 2"
    "collaudo_coach.py|py|chiaro|0||collaudo_coach.py"
    "collaudo_coach.py (regate lunghe)|py|chiaro|1||collaudo_coach.py --lungo"
    "impronta_macchina.py (solo numeri, indagine 21 nov)|py|chiaro|1||impronta_macchina.py"
    "collaudo_torneo_versione.py|py|chiaro|0||collaudo_torneo_versione.py"
    "collaudo_rotta_assoluta.py|py|chiaro|0||collaudo_rotta_assoluta.py --regate 4 --dichiarati"
    "collaudo_nomi_rivali.py|py|chiaro|1||collaudo_nomi_rivali.py"
    "collaudo_carattere.py|py|chiaro|1||collaudo_carattere.py"
    "collaudo_etichette.py|py|chiaro|1||collaudo_etichette.py"
    "collaudo_stagione.py|py|chiaro|1||collaudo_stagione.py"
    "collaudo_stagione_amico.py|py|chiaro|1||collaudo_stagione_amico.py"
    "collaudo_nazionale_amico.py|py|chiaro|1||collaudo_nazionale_amico.py --vera"
    "collaudo_finale_amico.py|py|chiaro|1||collaudo_finale_amico.py --semi 1,2"
    "collaudo_bacheca.py|py|chiaro|1||collaudo_bacheca.py"
    "collaudo_premi_perche.py --veloce|py|chiaro|1||collaudo_premi_perche.py"
    "collaudo_premi_perche.py|py|chiaro|0||collaudo_premi_perche.py"
    "collaudo_errore_file.py|py|chiaro|0||collaudo_errore_file.py"
    "collaudo_giuria_virata.py|py|chiaro|0||collaudo_giuria_virata.py"
    "collaudo_fiocco_livello.py|py|chiaro|0||collaudo_fiocco_livello.py"
    "collaudo_virata_fiocco.py|py|chiaro|0||collaudo_virata_fiocco.py"
    "collaudo_fiocco_collo.py|py|chiaro|0||collaudo_fiocco_collo.py"
    "fiocco_consiglio.js|node|chiaro|0||fisica/fiocco_consiglio.js"
    "fiocco_farfalla.js|node|chiaro|0||fisica/fiocco_farfalla.js"
    "fiocco_sbandamento.js (equipaggio e sbandamento in virata, voci 200 e 222, 1.4.85)|node|chiaro|0||fisica/fiocco_sbandamento.js veloce"
    "collaudo_filetti_fiocco.py|py|chiaro|0||collaudo_filetti_fiocco.py"
    "collaudo_pancia_fiocco.py (il fiocco si gonfia dalla parte giusta, oss. 206, 1.4.83)|py|chiaro|0||collaudo_pancia_fiocco.py"
    "collaudo_farfalla_animata.py (la farfalla del fiocco passa in 2 secondi, voce 227, 1.5.6)|py|chiaro|0||collaudo_farfalla_animata.py"
    "collaudo_chiamata_strambata.py (E chiama la strambata del fiocco, voce 228, 1.5.7)|py|chiaro|0||collaudo_chiamata_strambata.py"
    "collaudo_compagno.py C3 D1 C7 C8 (il compagno quando timoni tu, voce 233, 1.5.14)|py|chiaro|0||collaudo_compagno.py C3 C7 C8"
    "collaudo_compagno.py C1 (il compagno, giri di boe, voce 233, 1.5.14)|py|chiaro|0||collaudo_compagno.py C1"
    "collaudo_compagno.py semi=101-120 C1 C3 (il compagno, semi di conferma, voce 233, 1.5.14)|py|chiaro|0||collaudo_compagno.py semi=101-120 C1 C3"
    "collaudo_prodiere.py T1 T2 T3 T6 T10 T8 (fare il prodiere, voce 229, 1.5.10)|py|chiaro|0||collaudo_prodiere.py T1 T2 T3 T6 T10 T8"
    "collaudo_prodiere.py T4 T5 T9 (il prodiere coi robot, voce 229, 1.5.10)|py|chiaro|0||collaudo_prodiere.py T4 T5 T9"
    "collaudo_prodiere.py semi=101-160 T9 (il prodiere che segue i consigli, semi di conferma, voce 233, 1.5.12)|py|chiaro|0||collaudo_prodiere.py semi=101-160 T9"
    "collaudo_boe_prodiere.py (il timoniere gira le boe, 1.5.11)|py|chiaro|0||collaudo_boe_prodiere.py"
    "collaudo_boe_prodiere.py semi=101-103 (il timoniere gira le boe, 1.5.11)|py|chiaro|0||collaudo_boe_prodiere.py semi=101-103"
    "collaudo_base_randa.py (la base della randa, voce 202, 1.5.11)|py|chiaro|0||collaudo_base_randa.py"
    "collaudo_base_randa.py semi=101-120 (la base della randa, voce 202, 1.5.11)|py|chiaro|0||collaudo_base_randa.py semi=101-120"
    "collaudo_equipaggio_fiocco.py (l'equipaggio va avanti e indietro, voce 203, 1.5.9)|py|chiaro|0||collaudo_equipaggio_fiocco.py"
    "collaudo_vento_istruzioni.py (vento istantaneo, stringi troppo, istruzioni corte, 1.4.63)|py|chiaro|0||collaudo_vento_istruzioni.py"
    "collaudo_rivale_addosso.py (rivale che per cedere veniva addosso, voce 207, 1.4.63)|py|chiaro|0||collaudo_rivale_addosso.py"
    "collaudo_moviola_via.py|py|chiaro|0||collaudo_moviola_via.py"
    "collaudo_sei_barche.py --veloce|py|chiaro|1||collaudo_sei_barche.py"
    "collaudo_nazionale.py|py|chiaro|1||collaudo_nazionale.py"
    "collaudo_triangolo.py|py|chiaro|1||collaudo_triangolo.py 1 60"
    "collaudo_avversari_deriva.py|py|chiaro|0||collaudo_avversari_deriva.py"
    "collaudo_distacchi_testo.py|py|chiaro|1||collaudo_distacchi_testo.py"
    "collaudo_penalita_testo.py|py|chiaro|1||collaudo_penalita_testo.py"
    "collaudo_orologio_giri.py|py|chiaro|1||collaudo_orologio_giri.py"
    "collaudo_rotta.py|py|chiaro|0||collaudo_rotta.py"
    "collaudo_torneo.py (giocatore)|py|chiaro|0||collaudo_torneo.py --giocatore"
    "collaudo_raddrizzata.py|py|chiaro|1||collaudo_raddrizzata.py"
    "collaudo_virate2.py|py|chiaro|1||collaudo_virate2.py"
    "collaudo_distacchi.py|py|chiaro|1||collaudo_distacchi.py"
    "collaudo_avversari1b.py|py|chiaro|1||collaudo_avversari1b.py"
    "collaudo_lezioni.py|py|chiaro|0||collaudo_lezioni.py"
    "collaudo_quiz.py|py|chiaro|0||collaudo_quiz.py"
    "collaudo_rivedere.py|py|chiaro|0||collaudo_rivedere.py"
    "collaudo_esame.py|py|chiaro|0||collaudo_esame.py"
    "collaudo_carriera.py|py|chiaro|0||collaudo_carriera.py"
    "collaudo_libretto.py|py|chiaro|0||collaudo_libretto.py"
    "collaudo_menu_livelli.py|py|chiaro|0||collaudo_menu_livelli.py"
    "collaudo_preferenze.py|py|chiaro|0||collaudo_preferenze.py"
    "collaudo_deriva_lezioni.py|py|chiaro|0||collaudo_deriva_lezioni.py"
    "collaudo_deriva_superata.py|py|chiaro|0||collaudo_deriva_superata.py"
    "collaudo_deriva_superata.py (regate lunghe)|py|chiaro|1||collaudo_deriva_superata.py --lungo"
    "collaudo_finale.py|py|chiaro|0||collaudo_finale.py"
    "collaudo_finale_subito.py|py|chiaro|0||collaudo_finale_subito.py"
    "collaudo_finale.py (regate lunghe)|py|chiaro|1||collaudo_finale.py --lungo"
    "collaudo_sponsor.py|py|chiaro|0||collaudo_sponsor.py"
    "collaudo_percorso_lungo.py|py|chiaro|1||collaudo_percorso_lungo.py"
    "collaudo_coach_regata.py|py|chiaro|1||collaudo_coach_regata.py"
    "collaudo_carriera_file.py|py|chiaro|0||collaudo_carriera_file.py"
    "collaudo_regole_15_16.py|py|chiaro|0||collaudo_regole_15_16.py"
    "collaudo_regole_15_16.py (regate lunghe)|py|chiaro|1||collaudo_regole_15_16.py --lungo --regate 30"
    "collaudo_regola18.py (regola 18, voce 49)|py|chiaro|1||collaudo_regola18.py --regate 160 --semi-da 2901"
    "collaudo_regola17.py (chi supera da sottovento, voce 98)|py|chiaro|0||collaudo_regola17.py"
    "controllo_commenti.py|py|chiaro|0||controllo_commenti.py"
    "collaudo_prova_giri.py|py|chiaro|0||collaudo_prova_giri.py"
    "collaudo_carriera_esame.py|py|chiaro|0||collaudo_carriera_esame.py"
    "collaudo_carriera_intera.py|py|chiaro|0||collaudo_carriera_intera.py"
    "collaudo_pilota_lezioni.py (veloce)|py|chiaro|0||collaudo_pilota_lezioni.py --veloce"
    "collaudo_pilota_lezioni.py (semi 1-100)|py|chiaro|1||collaudo_pilota_lezioni.py --semi 1-100"
    "collaudo_pilota_lezioni.py (senza #collaudo)|py|chiaro|0||collaudo_pilota_lezioni.py --reale"
    "collaudo_competizione.py (veloce)|py|chiaro|0||collaudo_competizione.py --veloce"
    "collaudo_competizione.py (misura)|py|chiaro|1||collaudo_competizione.py"
    "collaudo_competizione.py (tastiera)|py|chiaro|1||collaudo_competizione.py --tastiera"
    "collaudo_regate.py (bastone)|py|chiaro|0|regate|collaudo_regate.py 6 0"
    "collaudo_regate.py (raffiche)|py|chiaro|0|regate|collaudo_regate.py 6 1"
    "collaudo_partenze.py|py|chiaro|0||collaudo_partenze.py"
    "collaudo_layline.py|py|chiaro|0||collaudo_layline.py"
    "collaudo_non_partite.py (bastone)|py|chiaro|1||collaudo_non_partite.py 0"
    "collaudo_non_partite.py (raffiche)|py|chiaro|1||collaudo_non_partite.py 1"
    "collaudo_non_partite.py (salti)|py|chiaro|1||collaudo_non_partite.py 2"
    "collaudo_non_partite.py (giri)|py|chiaro|1||collaudo_non_partite.py 3"
    "collaudo_aggressiva.py|py|chiaro|0||collaudo_aggressiva.py"
    "collaudo_contatto_senza_colpa.py|py|chiaro|0||collaudo_contatto_senza_colpa.py"
    "collaudo_pulsanti.py|py|chiaro|0||collaudo_pulsanti.py"
    "collaudo_ricarica.py|py|chiaro|0||collaudo_ricarica.py"
    "collaudo_versione.py|py|chiaro|0||collaudo_versione.py"
    "collaudo_linea.py|py|chiaro|0||collaudo_linea.py"
    "collaudo_vista.py|py|chiaro|0||collaudo_vista.py"
    "collaudo_strambata.py (6 nodi)|py|chiaro|0||collaudo_strambata.py 6 10"
    "collaudo_strambata.py (15 nodi)|py|chiaro|0||collaudo_strambata.py 15 10"
    "collaudo_suggerimento.py|py|chiaro|0||collaudo_suggerimento.py"
    "collaudo_pannello_flotta.py|py|chiaro|0||collaudo_pannello_flotta.py"
    "collaudo_pannello.py (1360x650)|py|chiaro|0||collaudo_pannello.py 1360 650"
    "collaudo_pannello_lezioni.py|py|chiaro|0||collaudo_pannello_lezioni.py"
    "collaudo_esercizi_regata.py|py|chiaro|0||collaudo_esercizi_regata.py"
    "collaudo_esame_nuove.py|py|chiaro|0||collaudo_esame_nuove.py"
    "collaudo_menu.py|py|chiaro|0||collaudo_menu.py"
    "collaudo_nomi.py|py|chiaro|0||collaudo_nomi.py"
    "collaudo_ricomincia.py|py|chiaro|0||collaudo_ricomincia.py"
    "collaudo_ordine_scuola.py|py|chiaro|0||collaudo_ordine_scuola.py"
    "collaudo_medaglie.py|py|chiaro|0||collaudo_medaglie.py"
    "collaudo_suoni.py|py|chiaro|0||collaudo_suoni.py"
    "collaudo_suoni_si_sentono.py|py|chiaro|0|audio|collaudo_suoni_si_sentono.py"
    "collaudo_suoni_zoom.py (volume e zoom, voce 70)|py|chiaro|0|audio|collaudo_suoni_zoom.py"
    "collaudo_suoni_stereo.py (suoni stereo e nuovi, voce 181)|py|chiaro|0|audio|collaudo_suoni_stereo.py"
    "collaudo_segnali_deriva.py (bandiere del via in Deriva, voce 67)|py|chiaro|0||collaudo_segnali_deriva.py"
    "collaudo_freccia.py (freccia dell'obiettivo, voce 72)|py|chiaro|0||collaudo_freccia.py"
    "collaudo_prova.py (versione di prova, salvataggi separati, 1.4.39)|py|chiaro|0||collaudo_prova.py"
    "collaudo_storico_rivali.py (storico dei rivali, voce 74)|py|chiaro|0||collaudo_storico_rivali.py"
    "collaudo_invarianti.py (invarianti, voce 116)|py|chiaro|0||collaudo_invarianti.py"
    "collaudo_431a.py (regola 43.1(a), voce 124)|py|chiaro|0||collaudo_431a.py"
    "collaudo_casi.py (giuria e casi ufficiali di World Sailing, voce 139)|py|chiaro|1||collaudo_casi.py"
    "collaudo_storico_frase.py (frase del Coach dallo storico, voce 74 passo 2 a)|py|chiaro|0||collaudo_storico_frase.py"
    "collaudo_marcatura.py (marcatura nell'ultima regata, voce 74; solo la parte altri)|py|chiaro|0||collaudo_marcatura.py altri"
    "collaudo_scuffia_arrivo.py (riquadro Raddrizza a regata finita)|py|chiaro|0||collaudo_scuffia_arrivo.py"
    "collaudo_raffiche_al_via.py (raffiche al via delle regate lunghe, voce 75)|py|chiaro|0||collaudo_raffiche_al_via.py"
    "collaudo_campo_q.py (Q in regata inquadra tutto il campo, voce 76)|py|chiaro|1||collaudo_campo_q.py"
    "collaudo_aiuto_scarso.py (aiuto scarso/buono, voce 48)|py|chiaro|1||collaudo_aiuto_scarso.py"
    "collaudo_lezione_salti.py (lezione 11, esercizio col vento persistente, voce 79)|py|chiaro|0||collaudo_lezione_salti.py"
    "collaudo_stare_fermi.py (lezione 18, stare fermi, voce 27)|py|chiaro|0||collaudo_stare_fermi.py"
    "collaudo_registrazioni_ricche.py (registrazioni più ricche, voce 55)|py|chiaro|1||collaudo_registrazioni_ricche.py"
    "collaudo_ritiro_provvisorio.py (ritiro provvisorio, voci 41 e 6)|py|chiaro|1||collaudo_ritiro_provvisorio.py"
    "collaudo_allenamento.py (allenamento, voce 36)|py|chiaro|1||collaudo_allenamento.py"
    "collaudo_allenamento_vento.py (vento e giornata scelti nell'allenamento, 1.4.40)|py|chiaro|0||collaudo_allenamento_vento.py"
    "collaudo_allenamento_flotta.py (allenamento fino a 24 barche, 1.4.64; una guida sola, 1.5.18)|py|chiaro|1||collaudo_allenamento_flotta.py"
    "collaudo_colonna_stretta.py (la colonna di destra stretta, voce 198, 1.4.91)|py|chiaro|1||collaudo_colonna_stretta.py"
    "collaudo_protesta.py (la protesta, voce 223, 1.4.89)|py|chiaro|1||collaudo_protesta.py"
    "collaudo_inverno.py (la stagione corta e l'inverno della prova, voce 141, 1.4.92)|py|chiaro|1||collaudo_inverno.py"
    "collaudo_fine_regata.py (schermata finale, punti di penalità, coppe di tappa, vento leggero, 1.4.93)|py|chiaro|1||collaudo_fine_regata.py"
    "collaudo_tappa.py (la tappa di prova con le scelte, voce 224, 1.4.96)|py|chiaro|1||collaudo_tappa.py"
    "collaudo_nuovo.py (il nuovo che ti segue, voce 224, 1.4.97)|py|chiaro|1||collaudo_nuovo.py"
    "collaudo_usura.py (la barca che si consuma, voce 224, 1.5.0)|py|chiaro|1||collaudo_usura.py"
    "collaudo_conti.py (i conti aperti e la sfida nella stagione, voce 224, 1.5.1)|py|chiaro|1||collaudo_conti.py"
    "collaudo_posti.py (un posto per tappa, il campo da provare, i migliori dopo la terza, voce 224, 1.5.2)|py|chiaro|1||collaudo_posti.py"
    "collaudo_storie.py (le lamentele, la beneficenza e la cena, voce 224, 1.5.4)|py|chiaro|1||collaudo_storie.py"
    "collaudo_giornale.py (la sfida per il posto ai migliori e la promessa al giornale, voce 224, 1.5.5)|py|chiaro|1||collaudo_giornale.py"
    "collaudo_avvenimenti.py (l'elenco delle scelte letto da gioco e strumento, voce 226, 1.4.99)|py|chiaro|1||collaudo_avvenimenti.py"
    "collaudo_diario.py (il diario della carriera, voce 141, 1.4.90)|py|chiaro|1||collaudo_diario.py"
    "collaudo_avanti.py (i rivali guardano avanti, 1.4.68)|py|chiaro|1||collaudo_avanti.py"
    "collaudo_velista.py (il velista passa da un lato all'altro, 1.4.43)|py|chiaro|0||collaudo_velista.py"
    "collaudo_rotta_lenta.py (rotta ottimale mai più lenta della barca, 1.4.50)|py|chiaro|0||collaudo_rotta_lenta.py"
    "collaudo_rotta_fiocco.py (rotta ottimale e layline della barca a due, 1.4.58)|py|chiaro|0||collaudo_rotta_fiocco.py"
    "collaudo_regata_fiocco.py (regate del Fiocco contro i rivali, 1.4.61)|py|chiaro|0||collaudo_regata_fiocco.py"
    "collaudo_rotta_pulsante.py (pulsante Rotta ottimale col calcolo a pezzi, 1.4.59)|py|chiaro|0||collaudo_rotta_pulsante.py"
    "collaudo_rotta_schermata.py (schede, linee e tratti della rotta ottimale, 1.4.60)|py|chiaro|0||collaudo_rotta_schermata.py"
    "collaudo_layline.py (torneo lungo, voce 66c)|py|chiaro|1||collaudo_layline.py --lungo"
    "collaudo_pannello.py (1360x768)|py|chiaro|0||collaudo_pannello.py 1360 768"
    "collaudo_fasce.py|py|chiaro|0||collaudo_fasce.py"
    "collaudo_fantasma.py|py|chiaro|0||collaudo_fantasma.py"
    "collaudo_registro.py|py|chiaro|1||collaudo_registro.py"
    "collaudo_giro_boa.py|py|chiaro|1||collaudo_giro_boa.py"
    "collaudo_registratore.py|py|chiaro|1||collaudo_registratore.py"
    "collaudo_registratore_barche.py|py|chiaro|1||collaudo_registratore_barche.py"
    "collaudo_laboratorio.py|py|chiaro|0||collaudo_laboratorio.py"
)

# Cosa guardare per i collaudi "ambiguo" (una riga ciascuno, dal rapporto atteso in docs/COLLAUDI.md).
nota() {
    case "$1" in
        "polare.js") echo "confronta a mano con circa 5,2 nodi a 45°, 6,3 a 90°, 4,5 a 180°, 2,7 a 30° con 10 nodi (dalla 1.3.61; 1.1.0-1.3.58: 4,6 / 6,0 / 4,1)" ;;
        "raffiche_e_virate.js") echo "virata riuscita in circa 3,4 s da 3,9 nodi e in circa 6,8 s da 1,9 nodi, fallita da fermi; raffica a 20 nodi senza reagire 61° (scuffia) con la scotta fissa e 62° (scuffia) col boma a 21° (dalla 1.3.61; 1.1.0-1.3.58: 3,9 / 7,5 / 65° / 52°)" ;;
        "collaudo_regole.py") echo "riga «ESITO: OK» (regole 10, 11, 12 e 13 nell'1b: 24 casi a mano dal regolamento, virata, e le due regole di sempre nell'1a)" ;;
        "collaudo_semaforo.py") echo "riga «ESITO: OK» (semaforo di precedenza: 16 regate dell'1b, colore uguale alla penalità, impostazione spenta, 1a senza semaforo)" ;;
        "collaudo_contatto_vero.py") echo "riga «ESITO: OK» (contatto fra gli scafi nell'1b: 8 coppie a mano nei due livelli, 6 regate col pilota nell'1a e nell'1b, 0 sovrapposizioni senza contatto, nessun contatto con gli scafi a più di 5 cm)" ;;
        "collaudo_salti2.py") echo "riga «ESITO: OK» (salti di vento dell'1b: libera, 12 regate nei salti col pilota, menu, pagina senza #collaudo)" ;;
        "collaudo_avversari1b.py") echo "FALLITO noto dalla 1.0.49: scenario 5 (tre barche alla boa) 7 su 10 contro 9; gli altri quattro devono restare 10 su 10" ;;
        "collaudo_virate2.py") echo "FALLITO noto dalla 1.0.31: avversari oltre la bolina + 15° nel 15-17% delle virate contro la soglia del 5% (quasi tutte manovre volute della guida); guardare che il numero non cresca" ;;
        "collaudo_boma2.py") echo "riga «ESITO: OK» (spingi il boma, Z, nell'1b: 9 uscite dall'angolo morto coi tasti veri, ripartenza, pannello, pagina senza #collaudo)" ;;
        "collaudo_timone2.py") echo "riga «ESITO: OK» (barca dell'1b: freccia fino a 35°, Maiusc fino a 45°, 12 virate guidate coi tasti, avviso di stallo, pagina senza #collaudo)" ;;
        "collaudo_moto_mare.py") echo "riga «ESITO: OK» (barca che balla sull'onda, solo disegno: testa d'albero ferma senza vento, almeno 4 px con 10 nodi, rollio al traverso e beccheggio in poppa, ritmo più fitto di bolina; 24.000 quadri)" ;;
        "collaudo_riquadro_regata.py") echo "riga «ESITO: OK» (60 partenze con caratteri degli avversari a caso, nessun eccesso del riquadro delle istruzioni; NON VALIDO se non ha visto il caso peggiore con tre prudenti)" ;;
        "collaudo_schermate.py") echo "l'ultima riga «errori: [...]» deve essere vuota; le schermate della linea d'arrivo (tests/output/L_*.png) si guardano a occhio" ;;
        "collaudo_pilota_lezioni.py (veloce)") echo "41 passi (dalla 1.3.58 anche «Stare fermi» della lezione 18; dalla 1.1.4-1.2.0 anche le lezioni B1-B5 e D1-D4, nascoste nel menu; D1-D3 con un esercizio, D4 solo teoria; dalla 1.2.1 D5-D7, con un esercizio in regata che questo pilota salta: lo misura collaudo_esercizi_regata.py), «guidando» completo in ogni passo, «ESITO: DA GUARDARE» con i soli casi noti dei semi 1-3 (1.11 La scotta: cazzare dopo un colpo lungo, 2.4 Barra sottovento dopo un colpo lungo, 6.3 La scuffia a mani ferme, voluto dalla 1.0.15; esito in docs/archivio/PROPOSTA-PILOTA-LEZIONI.md): un passo nuovo nell'elenco è un problema nuovo" ;;
        "collaudo_pilota_lezioni.py (semi 1-100)") echo "«guidando» non completato al più 1 volta su 100 per passo; «da guardare» con i casi noti dell'esito in docs/archivio/PROPOSTA-PILOTA-LEZIONI.md (1.9, 1.11, 1.12, 2.4, 2.5, 5.8, 6.2, 6.3) e, uguali in ogni giro dall'8 al 24 novembre 2026: 1.11 7, 3.3 1, 3.5 4, 5.8 guidando 5, 6.3 3 e 9 su 100 (dalla 1.3.59, barca M, semi 1-30: 6.3 a mani ferme 2 e dopo un colpo lungo 8 su 30; 5.8, 6.2, 2.6 da riguardare): numeri molto diversi o passi nuovi sono un problema" ;;
        "collaudo_pilota_lezioni.py (senza #collaudo)") echo "«3 tentativi su 3 con entrambi i passi completati»" ;;
        "collaudo_lezioni.py") echo "ogni passo deve risultare completato, salvo i casi di attesa noti scritti nello script" ;;
        "collaudo_regate.py (bastone)"|"collaudo_regate.py (raffiche)") echo "nessun avversario deve restare «BLOCCATA» (semi 1-6, passi fissi: stesso risultato a ogni giro); la riga «riepilogo» dà la mediana d'arrivo, confrontabile fra versioni" ;;
        "collaudo_layline.py") echo "ESITO: OK: P1 12 casi su 12 e pixel gialli con le linee più che senza, P2 angolo della polare e barca entro 2 m dalla boa, P4 pagina senza #collaudo (1.2.23, PROPOSTA-LAYLINE.md)" ;;
        "collaudo_partenze.py") echo "con 3 e 5 minuti ritardo mediano entro circa 12s, distanza minima almeno 20 m, avvicinamento minimo almeno 14 m (dal 13 ottobre 2026 a passi fissi con i semi 1-10: stesso risultato a ogni giro); riga «anticipi allo sparo: OK» (ogni barca anticipata di nuovo dietro la linea entro 60 s; metri oltre la linea, frequenza, anticipo e la riga «oltre 10 m» solo stampati)" ;;
        "collaudo_carattere.py") echo "A-K1 più di 1000 confronti e 0 sbagliati, A-K2 200 gruppi con le quote giuste, A-K3 media fra 0,8 e 1,2, A-K6 più di 1000 confronti con l'amico (voce 167 A)" ;;
        "collaudo_aggressiva.py") echo "almeno il 90% degli incontri evitabili a ogni distanza (semi fissi)" ;;
        "collaudo_strambata.py (6 nodi)") echo "nessuna scuffia" ;;
        "collaudo_strambata.py (15 nodi)") echo "nessuna scuffia, sbandamento 15-60 gradi" ;;
        "collaudo_pannello.py (1360x650)") echo "«pannello che eccede: nessuno» e «eccesso massimo del pannello (pixel): 0» (dalla 1.0.2 nessun passo sfora; qualunque eccesso è un problema nuovo); riga dei tasti 0 px, «errori: []» e «caratteri del gioco caricati: True»" ;;
        "collaudo_pannello.py (1360x768)") echo "«pannello che eccede: nessuno» (anche la riga dei tasti), «errori: []» e «caratteri del gioco caricati: True» (dalla 0.19.2 richiede facce Barlow davvero caricate)" ;;
        "collaudo_fasce.py") echo "giro GitHub del 1 novembre 2026 (1.1.6, barca dell'1b): prove 1-4 a 79,2/124,4/158,7/285,8-286,5 s per ogni vento, 8 su 8 (oro mancato nella 4 fino alla 1.2.10; dalla 1.2.11 le bande sono ritarate e le controlla collaudo_medaglie.py); prova 5 finite 24 su 24, quasi tutte 299-313 s con 1-4 corse lunghe (fino a 741 s). Prima: con la linea d'arrivo (0.19): dalla 1.0.6 (barca nuova e pilota corretto), valori della sandbox: prove 1-4 a 79,6/124,2/161,8/285,1 s per ogni vento, 8 su 8; prova 5 finite 23 su 24, mediana 304,6 s, con circa 7 corse lunghe (556-897 s) da capire; fino alla 1.0.5, sul PC di Ale: 92,1/142,6/196,4/333,3, prova 5 19 su 24, mediana 353,6 s (nella sandbox la prova 5 varia: 18-21 su 24, mediana 353,6-354,6)" ;;
        "collaudo_fantasma.py") echo "la prova deve completarsi e il fantasma risultare salvato" ;;
        "collaudo_competizione.py (tastiera)") echo "riga «ESITO: OK» (piazzamento salvato con avversari, niente con «nessuno»); «ESITO: NON VALIDO» vuol dire che il pilota da tastiera non è arrivato in fondo: non è un errore del gioco, si rilancia" ;;
        "collaudo_registro.py") echo "riga finale «ESITO: 15 su 15 verifiche riuscite»" ;;
        "collaudo_giro_boa.py") echo "finisce solo girando la boa a sinistra; «giri sbagliati» deve essere 1 nei casi sbagliati" ;;
        *) echo "confronta l'uscita con l'esito atteso in docs/COLLAUDI.md" ;;
    esac
}

# Un nome di file sicuro per l'uscita salvata di un collaudo.
safe_name() { echo "$1" | sed -E 's/[^A-Za-z0-9_.-]+/_/g'; }

# Filtra con --solo (sottostringa nel nome; dal 29 nov 2026 anche piu' testi separati da «,», per esempio --solo regole_15_16,regola18).
FILTERED=()
IFS=',' read -r -a PEZZI_SOLO <<< "$SOLO"
for t in "${TESTS[@]}"; do
    name="${t%%|*}"; tieni=0
    [ -z "$SOLO" ] && tieni=1
    for x in "${PEZZI_SOLO[@]}"; do [[ -n "$x" && "$name" == *"$x"* ]] && tieni=1; done
    [ "$tieni" = 1 ] && FILTERED+=("$t")
done
if [ "${#FILTERED[@]}" = 0 ]; then
    echo "nessun collaudo corrisponde a --solo $SOLO" >&2
    exit 2
fi

# Con --parte K/N tiene un collaudo ogni N: prima i lunghi a turno, poi gli altri continuando il turno,
# così i lunghi non finiscono tutti nello stesso pezzo. L'ordine dentro il pezzo resta quello della tabella.
if [ -n "$PARTE" ]; then
    K=${PARTE%/*}; N=${PARTE#*/}
    declare -A TURNO
    c=0
    for pass in 1 0; do
        for t in "${FILTERED[@]}"; do
            IFS='|' read -r _n _r _e lungo _rest <<< "$t"
            [ "$lungo" = "$pass" ] || continue
            TURNO["$t"]=$(( c % N + 1 )); c=$((c+1))
        done
    done
    PEZZO=()
    for t in "${FILTERED[@]}"; do
        [ "${TURNO[$t]}" = "$K" ] && PEZZO+=("$t")
    done
    echo "--parte $K/$N: ${#PEZZO[@]} collaudi su ${#FILTERED[@]}"
    FILTERED=("${PEZZO[@]}")
fi

if [ "$DRY_RUN" = 1 ]; then
    for t in "${FILTERED[@]}"; do
        IFS='|' read -r name runtime esito lungo lock cmdline <<< "$t"
        read -ra parts <<< "$cmdline"
        script="${parts[0]}"; args=("${parts[@]:1}")
        if [ "$runtime" = py ]; then cmd=("$VENV_PY" "$REPO/tests/$script" "${args[@]}")
        else cmd=(node "$REPO/tests/$script" "${args[@]}"); fi
        if [ "$lungo" = 1 ] && [ "$VELOCE" = 1 ]; then
            echo "$name: SALTATO (--veloce) — ${cmd[*]}"
        elif { [ "$runtime" = py ] && [ "$HAVE_VENV" = 0 ]; } || { [ "$runtime" = node ] && [ "$HAVE_NODE" = 0 ]; }; then
            echo "$name: SALTATO (ambiente non pronto) — ${cmd[*]}"
        else
            echo "$name: ${cmd[*]}"
        fi
    done
    exit 0
fi

# Spacchetta i campi in array paralleli, indicizzati 0..M-1, nell'ordine originale (o filtrato da --solo).
M=${#FILTERED[@]}
declare -a NAME RUNTIME ESITO LUNGO LOCK CMDLINE
declare -a STATUS DURATA OUTFILE NOTE START
declare -A PID_IDX LOCK_COUNT
for ((i=0; i<M; i++)); do
    IFS='|' read -r NAME[i] RUNTIME[i] ESITO[i] LUNGO[i] LOCK[i] CMDLINE[i] <<< "${FILTERED[i]}"
done

TS=$(date +%Y%m%d-%H%M%S)
OUTDIR="$REPO/tests/output/lancia_tutti/$TS"
mkdir -p "$OUTDIR"

launch() {
    local idx=$1 cmdline="${CMDLINE[idx]}" runtime="${RUNTIME[idx]}" lock="${LOCK[idx]}"
    read -ra parts <<< "$cmdline"
    local script="${parts[0]}" args=("${parts[@]:1}")
    local cmd
    if [ "$runtime" = py ]; then cmd=("$VENV_PY" "$REPO/tests/$script" "${args[@]}")
    else cmd=(node "$REPO/tests/$script" "${args[@]}"); fi
    OUTFILE[idx]="$OUTDIR/$(safe_name "${NAME[idx]}").txt"
    START[idx]=$(date +%s.%N)
    "${cmd[@]}" > "${OUTFILE[idx]}" 2>&1 &
    local pid=$!
    PID_IDX[$pid]=$idx
    RUNNING=$((RUNNING + 1))
    [ -n "$lock" ] && LOCK_COUNT[$lock]=$(( ${LOCK_COUNT[$lock]:-0} + 1 ))
}

collect() {
    local pid rc idx lock fine durata name esito
    wait -n -p pid
    rc=$?
    idx=${PID_IDX[$pid]}
    unset 'PID_IDX[$pid]'
    RUNNING=$((RUNNING - 1))
    lock="${LOCK[idx]}"
    if [ -n "$lock" ]; then
        LOCK_COUNT[$lock]=$(( LOCK_COUNT[$lock] - 1 ))
        [ "${LOCK_COUNT[$lock]}" -le 0 ] && unset 'LOCK_COUNT[$lock]'
    fi
    fine=$(date +%s.%N)
    durata=$(awk -v a="${START[idx]}" -v b="$fine" 'BEGIN{printf "%.1fs", b-a}')
    DURATA[idx]="$durata"
    name="${NAME[idx]}"; esito="${ESITO[idx]}"
    if [ "$esito" = chiaro ]; then
        if [ "$rc" = 0 ]; then STATUS[idx]=OK; echo "$name: OK ($durata)"; ora_passa "$idx"
        elif [ "$rc" = 3 ]; then STATUS[idx]=NON_VALIDO; echo "$name: NON VALIDO (ambiente) ($durata)"   # codice 3: misura non valida per l'ambiente, per esempio caratteri mancanti
        else fallito "$idx"; fi
    else
        if [ "$rc" = 0 ]; then STATUS[idx]=DA_CONTROLLARE; echo "$name: DA CONTROLLARE ($durata) — $(nota "$name")"; ora_passa "$idx"
        else fallito "$idx"; fi
    fi
}

# Un collaudo uscito con errore: NOTO se fallisce esattamente come in tests/fallimenti_noti.txt, altrimenti FALLITO.
fallito() {
    local idx=$1 name="${NAME[$1]}" r stato motivo
    r=$("$NOTI_PY" "$REPO/tests/noti.py" esito "$name" "$BROWSER_NOME" "${OUTFILE[$1]}" 2>&1)
    stato="${r%%$'\t'*}"; motivo="${r#*$'\t'}"
    if [ "$stato" = NOTO ]; then
        STATUS[idx]=NOTO; NOTE[idx]="$motivo"; echo "$name: NOTO ($durata) — $motivo"
    elif [ "$stato" = ALBIT ]; then
        STATUS[idx]=AL_BIT; NOTE[idx]="$motivo"; echo "$name: CAMBIATO AL BIT ($durata) — $motivo"
    elif [ "$stato" = TEMPO ] && [ "${GITHUB_ACTIONS:-}" = true ]; then
        STATUS[idx]=DA_CONTROLLARE; NOTE[idx]="solo misure di tempo, su GitHub non fanno rosso: $motivo"; echo "$name: DA CONTROLLARE ($durata) — ${NOTE[idx]}"
    else
        STATUS[idx]=FALLITO
        if [ "$stato" = TEMPO ]; then NOTE[idx]="solo misure di tempo (su GitHub sarebbe DA CONTROLLARE): $motivo"
        elif [ "$stato" = NUOVO ] && [ "$motivo" != "non è nell'elenco dei fallimenti noti" ]; then NOTE[idx]="$motivo"
        elif [ "$stato" != NUOVO ]; then NOTE[idx]="noti.py: $r"; fi
        echo "$name: FALLITO ($durata)${NOTE[idx]:+ — ${NOTE[idx]}}"
    fi
}

# Un collaudo passato che nell'elenco ha una voce «noto»: va detto, perché la voce è da togliere.
ora_passa() {
    if "$NOTI_PY" "$REPO/tests/noti.py" c-e "${NAME[$1]}" "$BROWSER_NOME" 2>/dev/null; then
        ORA_PASSA+=("${NAME[$1]}")
    fi
}

RUNNING=0
pending=()
T0=$(date +%s)
for ((i=0; i<M; i++)); do
    if [ "${LUNGO[i]}" = 1 ] && [ "$VELOCE" = 1 ]; then
        STATUS[i]=SALTATO; NOTE[i]="(--veloce, collaudo lungo)"
        echo "${NAME[i]}: SALTATO ${NOTE[i]}"
        continue
    fi
    if { [ "${RUNTIME[i]}" = py ] && [ "$HAVE_VENV" = 0 ]; } || { [ "${RUNTIME[i]}" = node ] && [ "$HAVE_NODE" = 0 ]; }; then
        STATUS[i]=SALTATO; NOTE[i]="(ambiente non pronto)"
        echo "${NAME[i]}: SALTATO ${NOTE[i]}"
        continue
    fi
    pending+=("$i")
done

while [ "${#pending[@]}" -gt 0 ] || [ "$RUNNING" -gt 0 ]; do
    launched_any=1
    while [ "$launched_any" = 1 ]; do
        launched_any=0
        for p in "${!pending[@]}"; do
            idx="${pending[p]}"
            lock="${LOCK[idx]}"
            if [ "$RUNNING" -lt "$MAXJOBS" ] && { [ -z "$lock" ] || [ -z "${LOCK_COUNT[$lock]:-}" ]; }; then
                launch "$idx"
                unset 'pending[p]'
                launched_any=1
                break
            fi
        done
    done
    [ "$RUNNING" -gt 0 ] && collect
done
T1=$(date +%s)

OK=0; FALLITI=0; DA_CONTROLLARE=0; SALTATI=0; NON_VALIDI=0; NOTI=0; AL_BIT=0
for ((i=0; i<M; i++)); do
    case "${STATUS[i]}" in
        OK) OK=$((OK+1)) ;;
        FALLITO) FALLITI=$((FALLITI+1)) ;;
        DA_CONTROLLARE) DA_CONTROLLARE=$((DA_CONTROLLARE+1)) ;;
        SALTATO) SALTATI=$((SALTATI+1)) ;;
        NON_VALIDO) NON_VALIDI=$((NON_VALIDI+1)) ;;
        NOTO) NOTI=$((NOTI+1)) ;;
        AL_BIT) AL_BIT=$((AL_BIT+1)) ;;
    esac
done

echo
echo "FALLITI:"
if [ "$FALLITI" = 0 ]; then
    echo "  nessuno"
else
    for ((i=0; i<M; i++)); do
        [ "${STATUS[i]}" = FALLITO ] || continue
        echo "  - ${NAME[i]} — ${OUTFILE[i]#$REPO/}"
        [ -n "${NOTE[i]:-}" ] && echo "      >> ${NOTE[i]}"
        tail -n 15 "${OUTFILE[i]}" | sed 's/^/      /'
    done
fi

if [ "$NON_VALIDI" -gt 0 ]; then
    echo
    echo "NON VALIDI PER L'AMBIENTE (il gioco non è in causa: rilanciare dove l'ambiente è completo):"
    for ((i=0; i<M; i++)); do
        [ "${STATUS[i]}" = NON_VALIDO ] || continue
        echo "  - ${NAME[i]} — ${OUTFILE[i]#$REPO/}"
        tail -n 3 "${OUTFILE[i]}" | sed 's/^/      /'
    done
fi

echo
echo "DA CONTROLLARE:"
if [ "$DA_CONTROLLARE" = 0 ]; then
    echo "  nessuno"
else
    for ((i=0; i<M; i++)); do
        [ "${STATUS[i]}" = DA_CONTROLLARE ] || continue
        if [ -n "${NOTE[i]:-}" ]; then echo "  - ${NAME[i]} — ${NOTE[i]}"; else echo "  - ${NAME[i]} — $(nota "${NAME[i]}")"; fi
        tail -n 4 "${OUTFILE[i]}" | sed 's/^/      /'
    done
fi

echo
echo "NOTI (falliti esattamente come già sappiamo, tests/fallimenti_noti.txt; non fanno diventare rosso il giro):"
if [ "$NOTI" = 0 ]; then
    echo "  nessuno"
else
    for ((i=0; i<M; i++)); do
        [ "${STATUS[i]}" = NOTO ] || continue
        echo "  - ${NAME[i]} — ${NOTE[i]}"
    done
fi
echo
echo "CAMBIATI AL BIT (solo confronti al bit, dichiarati nella prima voce del CHANGELOG.md; non fanno diventare rosso il giro):"
if [ "$AL_BIT" = 0 ]; then
    echo "  nessuno"
else
    for ((i=0; i<M; i++)); do
        [ "${STATUS[i]}" = AL_BIT ] || continue
        echo "  - ${NAME[i]} — ${NOTE[i]}"
        grep -F "[al bit]" "${OUTFILE[i]}" | head -n 3 | sed 's/^/      /'
    done
fi
if [ "${#ORA_PASSA[@]}" -gt 0 ]; then
    echo
    echo "ERANO FALLIMENTI NOTI E ORA PASSANO (togliere la voce da tests/fallimenti_noti.txt, dicendolo):"
    for n in "${ORA_PASSA[@]}"; do echo "  - $n"; done
fi

echo
echo "OK:"
if [ "$OK" = 0 ]; then
    echo "  nessuno"
else
    for ((i=0; i<M; i++)); do
        [ "${STATUS[i]}" = OK ] || continue
        echo "  - ${NAME[i]} (${DURATA[i]})"
    done
fi

if [ "$SALTATI" -gt 0 ]; then
    echo
    echo "Saltati:"
    for ((i=0; i<M; i++)); do
        [ "${STATUS[i]}" = SALTATO ] || continue
        echo "  - ${NAME[i]} ${NOTE[i]}"
    done
fi

echo
echo "Riepilogo: $OK OK, $FALLITI falliti, $NOTI noti, $AL_BIT cambiati al bit (dichiarati), $NON_VALIDI non validi per l'ambiente, $DA_CONTROLLARE da controllare, $SALTATI saltati. Tempo totale: $((T1-T0))s."
echo "Uscita completa di ogni collaudo in: ${OUTDIR#$REPO/}/"

if [ "$FALLITI" = 0 ]; then
    exit 0
else
    exit 1
fi
