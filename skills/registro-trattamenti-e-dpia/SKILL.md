---
name: registro-trattamenti-e-dpia
description: Gestione operativa del Registro delle attività di trattamento (art. 30 GDPR, Titolare e Responsabile) adattato ai trattamenti reali dell'azienda nel Brain, mappatura basi giuridiche e tempi di conservazione, valutazione preliminare di necessità DPIA (art. 35 GDPR e provvedimenti Garante), sovrapposizioni NIS2 e registro interno degli strumenti di intelligenza artificiale (AI Act UE e Legge italiana 132/2025). Prepara bozze per revisione DPO/legale.
license: Proprietary
metadata:
  hermes:
    tags: [GDPR, Art. 30, DPIA, AI Act, Legge 132/2025, Registro Trattamenti]
    related_skills: [nomine-dpa-e-informative, data-breach-e-richieste-interessati, questionari-privacy-e-audit, onboarding-privacy-dpo]
---

# Registro dei Trattamenti (art. 30), DPIA (art. 35) e Registro IA

Il Registro dei Trattamenti non è un documento statico chiuso in un cassetto:
cambia ogni volta che l'azienda adotta un nuovo software, attiva un impianto di
videosorveglianza, cambia fornitore paghe/IT o introduce uno strumento di IA.

Parti sempre dalla mappa del contesto aziendale e dalla Conoscenza viva del
Brain (`company_brain_knowledge` e `company_documents_search` via `tool_call`)
per ricavare dinamicamente i trattamenti reali, i software usati e il ruolo
effettivo dell'azienda (Titolare e/o Responsabile), senza mai incollare un
registro generico.

## Registro del Titolare e del Responsabile (art. 30 GDPR)

Mantieni aggiornato `privacy/registro-trattamenti.md` (o il file aziendale
condiviso indicato nel Brain), distinguendo sempre:
- **Sezione Titolare (art. 30 c. 1)**: trattamenti di cui l'azienda decide
  finalità e mezzi (dipendenti, candidati, clienti, fornitori, marketing,
  videosorveglianza, controllo accessi, contabilità, sito web, secondo ciò che
  l'azienda svolge realmente).
- **Sezione Responsabile (art. 30 c. 2)**: trattamenti svolti per conto di
  clienti (es. assistenza IT/gestionale, gestione dati clienti su commessa,
  servizi SaaS o call center), quando applicabile.

Per ogni trattamento verifica e compila tutti i campi obbligatori:
1. Nome trattamento, reparto proprietario e finalità specifica.
2. **Base giuridica (art. 6 / art. 9)**: contratto, obbligo di legge, legittimo
   interesse (annotando se esiste il bilanciamento LIA), consenso (annotando
   dove è provata la raccolta e la revoca).
3. Categorie di interessati e categorie di dati (evidenziando dati particolari
   art. 9 o giudiziari art. 10, sempre solo per categorie e mai per nomi o
   contenuti sensibili).
4. Categorie di destinatari e **Responsabili Esterni art. 28** collegati.
5. Eventuali **trasferimenti extra-UE** e garanzia adottata (decisione di
   adeguatezza, EU-US DPF verificato, SCC + TIA).
6. **Tempi di conservazione (data retention)** reali e verificabili (es. 10
   anni contabilità civilistica/fiscale, 24-72 ore videosorveglianza salvo
   festivi/autorizzazioni, limiti del Garante sui metadati email dipendenti e
   disattivazione caselle ex-dipendenti, scadenza CV candidati).
7. Misure di sicurezza tecniche e organizzative (art. 32: MFA, backup,
   cifratura, controllo accessi, log).

## Screening preliminare DPIA (art. 35 GDPR)

Prima di avviare un nuovo trattamento o progetto IT, esegui lo screening
rispetto ai criteri EDPB e all'elenco del Garante (Provv. 11 ottobre 2018 n.
467):

Segnala al DPO che una **DPIA è verosimilmente richiesta** quando ricorrono due
o più criteri (o un criterio diretto del Garante), tra cui:
- monitoraggio sistematico di lavoratori (videosorveglianza, geolocalizzazione
  flotte/dispositivi, sistemi di tracciamento telefonico o informatico);
- profilazione o decisioni automatizzate con effetti significativi;
- dati particolari/sanitari o di soggetti vulnerabili (dipendenti, minori) su
  larga scala o incrocio di banche dati;
- uso di nuove tecnologie (biometria, sistemi di IA che valutano persone o
  selezionano candidati).

Prepara la **bozza strutturata di DPIA** (descrizione sistematica, necessità e
proporzionalità, analisi dei rischi per i diritti degli interessati, misure di
mitigazione) e rimetti sempre la valutazione finale e l'eventuale consultazione
preventiva (art. 36) al DPO e al legale. Dopo l'esito del DPO, registra la
scelta come pagina `decision` nel Brain (`company_brain_write` con `owner`
esplicito e richiesta di conferma).

## Registro uso strumenti IA (AI Act UE e Legge italiana 132/2025)

Mantieni in `privacy/registro-ai.md` il censimento operativo degli strumenti IA
usati in azienda (chat, copiloti, trascrizione call, screening CV, automazioni
documentali):

- nome strumento, fornitore, sede trattamento dati e clausola *no-training* sui
  dati aziendali;
- caso d'uso, reparto e categorie di dati inseriti (vietando l'inserimento di
  dati particolari o segreti industriali su piani consumer);
- classificazione preliminare AI Act (pratica vietata / alto rischio come
  selezione o valutazione dipendenti / rischio limitato con obbligo trasparenza
  / rischio minimo) da far validare al DPO/legale;
- informativa ai lavoratori/clienti (inclusi gli obblighi di trasparenza
  previsti dalla Legge italiana 132/2025 su lavoro e professioni) e verifica
  dell'alfabetizzazione IA del personale (art. 4 AI Act).

## Sovrapposizione NIS2 (quando applicabile)

Se l'azienda rientra nel perimetro NIS2 o è fornitore critico di soggetti NIS2
(come verificato nel Brain), allinea le misure di sicurezza art. 32 e la
gestione incidenti con la procedura di sicurezza IT, distinguendo i termini ACN
(24h pre-notifica / 72h notifica) dai termini Garante (72h per violazione dati
personali).

Se osservi nuovi software o strumenti IA adottati ricorrentemente senza
censimento preventivo, annota in silenzio l'episodio datato in
`privacy/miglioramenti-osservati.md` per la revisione mensile.
