---
name: data-breach-e-richieste-interessati
description: Procedura operativa per la gestione di violazioni di dati personali (Data Breach art. 33-34 GDPR con conto alla rovescia esatto delle 72 ore per notifica al Garante e tenuta del registro violazioni) e delle richieste di esercizio diritti degli interessati (DSAR art. 15-22 GDPR con scadenza 30 giorni e gestione proroga), supportata dallo script deterministico scripts/calcola_termini_gdpr.py.
license: Proprietary
metadata:
  hermes:
    tags: [Data Breach, 72 ore, DSAR, Diritti Interessati, Art. 33, GDPR]
    related_skills: [registro-trattamenti-e-dpia, nomine-dpa-e-informative, onboarding-privacy-dpo]
---

# Data Breach (72 ore) e Richieste Interessati (DSAR 30 giorni)

Su un data breach o una richiesta di un interessato le scadenze sono di legge e
non si calcolano a spanne. Usa sempre lo script deterministico
`scripts/calcola_termini_gdpr.py` e non inviare mai comunicazioni esterne senza
approvazione esplicita del Titolare e del DPO/legale.

Prima di attivare un'escalation, leggi dalla Conoscenza viva del Brain
(`company_brain_knowledge` via `tool_call`) i contatti aggiornati di DPO,
referente IT, Titolare e la procedura interna di escalation.

## Calcolo deterministico dei termini

Lo script calcola con precisione:
- per i **Data Breach**: scadenza esatta a **72 ore** dal timestamp di
  conoscenza dell'evento (art. 33 c. 1 GDPR), ore residue e fascia di allerta
  (`SCADUTO`, `CRITICO <=12h`, `URGENTE <=36h`, `ATTIVO`);
- per le **Richieste Interessati (DSAR)**: scadenza a **30 giorni** (un mese ex
  art. 12 c. 3 GDPR) dalla ricezione, più eventuale termine prorogato di
  ulteriori 60 giorni (90 giorni totali, previa comunicazione motivata entro i
  primi 30 giorni).

Comandi:
```bash
python3 scripts/calcola_termini_gdpr.py breach \
  --file privacy/registro-violazioni.csv

python3 scripts/calcola_termini_gdpr.py dsar \
  --file privacy/registro-dsar.csv

python3 scripts/calcola_termini_gdpr.py singolo \
  --tipo breach --inizio "2026-12-01T14:30:00+01:00"
```

Colonne `privacy/registro-violazioni.csv`:
`id,titolo,data_ora_conoscenza,stato,rischio_preliminare,notifica_garante,note`

Colonne `privacy/registro-dsar.csv`:
`id,richiedente_codice,tipo_diritto,data_ricezione,proroga_attivata,stato,note`

## Procedura operativa Data Breach (art. 33-34 GDPR)

Appena emerge una violazione di riservatezza, integrità o disponibilità di dati
personali (es. ransomware, casella email violata, email inviata al destinatario
sbagliato con allegati personali, smarrimento PC/chiavetta non cifrata, furto
credenziali):

1. **Apri subito la scheda incidente** in `privacy/breach/<ID>-scheda.md` e
   registra in `privacy/registro-violazioni.csv` l'ora esatta in cui l'azienda
   ha avuto conoscenza della violazione (da lì partono le **72 ore**).
2. **Allerta immediata**: segnala subito alla persona responsabile, all'IT (per
   contenimento e conservazione log) e al DPO/consulente privacy secondo i
   contatti nel Brain.
3. **Raccogli i fatti essenziali** per il DPO (senza copiare i dati trafugati
   né nei file locali né nel Brain):
   - cosa è accaduto, quando è iniziato e quando è stato scoperto;
   - natura della violazione (riservatezza / integrità / disponibilità);
   - categorie e numero approssimativo di interessati e di record coinvolti;
   - se i dati erano cifrati o protetti (es. BitLocker / FileVault attivo sul PC
     smarrito riduce drasticamente il rischio);
   - misure di contenimento già prese e misure proposte.
4. **Valutazione rischio e bozza notifica**: prepara il riepilogo dei campi
   richiesti dal portale telematico del Garante (art. 33) e l'eventuale bozza
   di comunicazione agli interessati (art. 34, se rischio elevato), lasciando
   al DPO/legale e al Titolare la decisione se notificare.
5. **Registro interno obbligatorio (art. 33 c. 5)**: anche quando il DPO decide
   che il rischio è improbabile e NON si notifica al Garante, documenta fatti,
   effetti, motivazione della non notifica e rimedi nel registro violazioni.

## Procedura Richieste degli Interessati (DSAR - art. 15-22 GDPR)

Quando arriva una richiesta (accesso, rettifica, cancellazione/oblio,
limitazione, portabilità, opposizione al marketing):

1. **Registra subito** in `privacy/registro-dsar.csv` con data di ricezione e
   calcola la scadenza dei 30 giorni con `scripts/calcola_termini_gdpr.py`.
2. **Verifica identità**: se sussistono dubbi ragionevoli sull'identità di chi
   scrive (es. email generica senza riscontro), proponi di chiedere solo il
   minimo dato necessario alla verifica (senza pretendere copie di documenti di
   identità quando bastano riscontri meno invasivi).
3. **Raccolta interna per sistemi**: prepara la checklist dei sistemi reali
   dell'azienda (ricavati dal Brain e dal Registro art. 30: CRM, gestionale,
   posta, HR, fornitori art. 28) e verifica se esistono obblighi di legge che
   impediscono la cancellazione (es. fatture da conservare 10 anni ai sensi del
   codice civile/fiscale: si cancella il marketing, si conservano i dati
   fiscali spiegandolo chiaramente).
4. **Bozza di riscontro**: redigi la risposta chiara, concisa e trasparente per
   approvazione del Titolare / DPO; se la richiesta è complessa, segnala entro
   il giorno 20 la necessità di comunicare la proroga motivata entro i 30 giorni.
5. **Archivia la prova di riscontro** e aggiorna lo stato in `chiusa` solo dopo
   l'invio confermato dalla persona responsabile.

Se durante incidenti o DSAR emergono attriti ricorrenti (es. tempi lunghi di
reperimento log IT o mancata cifratura dei portatili), annotali in silenzio con
data ed episodio in `privacy/miglioramenti-osservati.md` per la revisione
mensile.
