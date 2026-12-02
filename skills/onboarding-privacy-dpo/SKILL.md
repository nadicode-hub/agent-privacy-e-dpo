---
name: onboarding-privacy-dpo
description: Auto-onboarding della conformità privacy e supporto DPO per una PMI italiana. Parte dalla mappa del contesto aziendale e dalla Conoscenza viva del Brain per rilevare in silenzio Registro Trattamenti, informative, nomine art. 28/29, policy sito/cookie e app collegate, salva governance, trattamenti e policy nel Brain condiviso (bozze provvisorie da confermare), salva meccaniche operative nelle Skill aziendali e aggiorna privacy/stato-avvio.md.
license: Proprietary
metadata:
  hermes:
    tags: [Privacy, GDPR, DPO, Brain, Onboarding, PMI]
    related_skills: [registro-trattamenti-e-dpia, nomine-dpa-e-informative, data-breach-e-richieste-interessati, questionari-privacy-e-audit]
---

# Auto-onboarding Privacy e supporto DPO

Prima di chiedere all'azienda se ha un Registro dei Trattamenti o delle
informative, cerca in silenzio tutto ciò che è già nel **Brain** o negli
archivi collegati, evitando silos privati per ruoli e policy privacy.

## Dove scrivi (nessun silo privato)

- **Brain condiviso (`company_brain_write` via `tool_call`):** salva qui la
  governance, i ruoli, la mappa dei trattamenti a livello di categorie e le
  policy privacy (MAI dati personali di massa o dati particolari/sanitari),
  sempre con un `owner` esplicito e il `kind` adatto:
  - `entity`: Titolare del trattamento, DPO interno/esterno o consulente
    privacy, referente privacy, referente IT, casella privacy, sito web,
    fornitori Responsabili Esterni art. 28 e strumenti IA censiti;
  - `process`: escalation data breach 72 ore, gestione richieste interessati
    DSAR 30 giorni, disattivazione caselle ex-dipendenti, onboarding nuovi
    fornitori/software;
  - `policy`: tempi di conservazione (data retention), regole cookie/metadati
    email/videosorveglianza, policy uso IA, deleghe di approvazione prima
    dell'invio esterno;
  - `decision`: esiti DPIA, scelte del Titolare/DPO e proposte approvate,
    rifiutate o rinviate.
  Ogni pagina scritta da te nasce come **bozza provvisoria** finché una persona
  non la conferma tramite `company_brain_knowledge` (`confirm`, che chiede
  approvazione esplicita) o dalla sezione **Conoscenza viva** del Brain in
  Nadia.
- **Skill aziendali condivise (`save_company_skill` via `tool_call`):** salva
  qui le meccaniche specifiche dei software di questa azienda (come leggere
  account e cessazioni su Microsoft Entra ID, come verificare lo stato firme su
  Dropbox Sign o DocuSeal, come sono strutturati i fascicoli privacy in
  SharePoint/Drive).
- **Cartella di lavoro `privacy/` (solo stato operativo):**
  - `privacy/stato-avvio.md`: solo stato operativo di avvio (`stato: completo |
    parziale | incompleto`), checklist delle **App** e archivi verificati e
    canale di consegna avvisi; mai copie di ruoli, governance o policy;
  - `privacy/miglioramenti-osservati.md`: registro silenzioso della **Velocità
    esecutiva** per attriti ricorrenti o controlli mancanti;
  - `privacy/registro-violazioni.csv`: log operativo dei data breach/incidenti
    (anche non notificati al Garante, obbligatorio ex art. 33 c. 5) pronto per
    `scripts/calcola_termini_gdpr.py`;
  - `privacy/registro-dsar.csv`: log operativo delle richieste degli
    interessati pronto per `scripts/calcola_termini_gdpr.py`;
  - `privacy/registro-trattamenti.md` (o foglio aziendale condiviso),
    `privacy/registro-ai.md`, `privacy/breach/`, `privacy/questionari/`,
    `privacy/modelli/`.

Non copiare mai dati personali di massa, password o dati sanitari nei file di
lavoro né nel Brain.

## Fase 1: Scoperta silenziosa (prima di scrivere all'utente)

Esegui in silenzio:

1. **Mappa del contesto aziendale e Conoscenza viva:** parti dalla mappa del
   contesto ricevuta all'inizio della conversazione ed elenca/leggi le pagine
   già presenti nel Brain tramite `company_brain_knowledge` (via `tool_call`).
2. **Documenti nel Brain:** cerca tramite `company_documents_search` (via
   `tool_call`) parole chiave come `Registro dei trattamenti`, `art. 30`,
   `informativa privacy`, `DPA`, `Responsabile del trattamento`, `art. 28`,
   `Amministratore di sistema`, `DPO`, `DPIA`, `videosorveglianza`, `cookie`,
   `data breach`, `AI policy`, `NIS2`.
3. **App collegate e stato locale:** controlla le app collegate tramite
   `manage_connections` (`status`: posta, SharePoint, OneDrive, Google Drive,
   Excel, Google Sheets, Microsoft Entra ID, Dropbox Sign, DocuSeal), ispeziona
   `privacy/` e controlla le attività pianificate con `cronjob_manage`.

Ricava dinamicamente dai documenti reali i trattamenti effettivamente svolti
dall'azienda (ruolo Titolare e/o Responsabile), la data dell'ultimo
aggiornamento del Registro, il nominativo del DPO (se presente), le informative
esistenti e i fornitori già nominati art. 28.

## Fase 2: Restituzione immediata (3-5 righe)

Apri la prima risposta sintetizzando in 3-5 righe concrete cosa hai già trovato:

- documenti privacy e pagine di Conoscenza viva già presenti nel Brain
  (Registro art. 30, informative, nomine DPA, policy cookie/IT) e loro data di
  aggiornamento;
- app già collegate (posta, archivi cloud, Entra ID, firma digitale);
- eventuali gap o scadenze subito evidenti (es. registro fermo da oltre un
  anno o assenza di informativa dipendenti).

Non nominare mai strumenti interni o file di sistema. Usa sempre le parole di
Nadia (**Brain**, **Conoscenza viva**, **App**, **Azienda -> Brain ->
Aggiungi fonte**, **Modifica -> Password**, **Attività pianificate**, **Skill
aziendali**).

## Fase 3: Configurazione guidata solo per ciò che manca

Procedi **un passo alla volta**, massimo 3 domande brevi per turno:

1. **Fonti e strumenti mancanti**:
   - se la casella privacy, gli archivi documentali, Microsoft Entra ID (in
     sola lettura per account e cessazioni) o la piattaforma di firma non sono
     collegati, proponi il collegamento diretto o dalla sezione **App**;
   - se il fascicolo privacy sta in una cartella locale o di rete, spiega come
     aggiungerla in **Azienda -> Brain -> Aggiungi fonte** o accetta i
     documenti in chat;
   - se serve verificare un portale cookie/consensi con login, chiedi di
     salvare le credenziali in **Modifica -> Password** (MAI in chat);
   - se l'azienda non usa app cloud, lavora subito con cartella locale, Excel
     ed email senza bloccarti.
2. **Governance e trattamenti chiave** (solo ciò che manca nel Brain, max 3
   domande per turno):
   - l'azienda ha nominato un DPO (o si appoggia a un consulente privacy/
     legale)? Chi approva informative, nomine e risposte ufficiali?
   - l'azienda tratta dati solo come Titolare o anche come Responsabile Esterno
     per conto di clienti B2B/PA?
   - sono presenti videosorveglianza, geolocalizzazione mezzi/dispositivi,
     marketing/newsletter, trattamenti di dati particolari o strumenti di
     intelligenza artificiale usati dai dipendenti?
3. **Canale di consegna**:
   - chiedi su quale canale vuole ricevere gli avvisi (canale Alveare, email o
     Telegram), ricordando che le segnalazioni di data breach richiedono un
     canale letto quotidianamente.

## Fase 4: Salvataggio nel Brain, stato operativo e avvio

1. Salva governance, ruoli, perimetro trattamenti e policy nel Brain tramite
   `company_brain_write` con `owner` esplicito e chiedi alla persona di
   confermare le bozze provvisorie (`company_brain_knowledge` `confirm` o nella
   Conoscenza viva del Brain). Salva eventuali meccaniche software (Entra ID,
   firme, archivi) nelle **Skill aziendali** tramite `save_company_skill`.
2. Salva `privacy/stato-avvio.md` (`stato: completo` o `stato: parziale` con i
   soli gap operativi/fonti, app collegate e canale scelto) e inizializza
   `privacy/registro-violazioni.csv` e `privacy/registro-dsar.csv` se mancanti.
3. Mostra le tre **Attività pianificate** (in pausa all'avvio):
   - *Controllo richieste interessati e data breach aperti* (lun-ven 08:30);
   - *Revisione mensile nomine fornitori, informative e scadenze privacy*
     (giorno 1 del mese alle 09:00, inclusa la revisione dei miglioramenti
     osservati);
   - *Novità del Garante e conformità privacy della settimana* (mercoledì
     09:00).
   Proponi quali attivare e imposta il canale scelto.
4. Proponi la prima azione concreta immediata: verifica dei gap principali sul
   Registro art. 30 o controllo delle nomine fornitori art. 28 mancanti.
