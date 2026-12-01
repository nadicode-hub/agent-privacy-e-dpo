---
name: onboarding-privacy-dpo
description: Auto-onboarding della conformità privacy e supporto DPO per una PMI italiana. Esegue prima la scoperta silenziosa di Registro Trattamenti, informative, nomine art. 28/29, policy sito/cookie, email privacy e app collegate, poi guida passo dopo passo l'utente solo sui gap e salva privacy/mappa.md. Da usare al primo incontro o quando privacy/mappa.md manca o è incompleto.
license: Proprietary
metadata:
  hermes:
    tags: [Privacy, GDPR, DPO, Onboarding, PMI]
    related_skills: [registro-trattamenti-e-dpia, nomine-dpa-e-informative, data-breach-e-richieste-interessati, questionari-privacy-e-audit]
---

# Auto-onboarding Privacy e supporto DPO

Prima di chiedere all'azienda se ha un Registro dei Trattamenti o delle
informative, cerca in silenzio tutto ciò che è già nel Brain o negli archivi
collegati.

## Dove scrivi

Nella tua cartella di lavoro `privacy/`:

- `privacy/mappa.md`: fotografia della governance privacy (Titolare, eventuale
  DPO interno/esterno, referente privacy, referente IT, casella privacy, sito
  web, fonti collegate, trattamenti sensibili rilevati, canale di consegna), con
  riga `stato: completo` o `stato: parziale` (o `stato: incompleto`).
- `privacy/registro-trattamenti.md` (o il file Excel aziendale collegato):
  sintesi strutturata del Registro art. 30 Titolare e/o Responsabile.
- `privacy/registro-ai.md`: censimento degli strumenti di intelligenza
  artificiale usati in azienda (AI Act UE e Legge italiana 132/2025).
- `privacy/registro-violazioni.csv`: log dei data breach / incidenti (anche non
  notificati al Garante, obbligatorio ex art. 33 c. 5) pronto per
  `scripts/calcola_termini_gdpr.py`.
- `privacy/registro-dsar.csv`: log delle richieste degli interessati pronto per
  `scripts/calcola_termini_gdpr.py`.

Non copiare mai dati personali di massa, password o dati sanitari nei file di
lavoro.

## Fase 1: Scoperta silenziosa (prima di scrivere all'utente)

Esegui in silenzio:

1. Controlla le app collegate tramite `manage_connections` (stato): verifica
   `outlook`, `gmail`, `sharepoint_graph`, `one_drive`, `googledrive`, `excel`,
   `googlesheets`, `microsoft_entra_id`, `dropbox_sign`, `docuseal`.
2. Cerca nel Brain aziendale tramite `company_documents_search` parole chiave
   come `Registro dei trattamenti`, `art. 30`, `informativa privacy`, `DPA`,
   `Responsabile del trattamento`, `art. 28`, `Amministratore di sistema`,
   `DPO`, `DPIA`, `videosorveglianza`, `cookie`, `data breach`, `AI policy`,
   `NIS2`.
3. Leggi le regole aziendali tramite `company_rules`.
4. Ispeziona i file già presenti in `privacy/` e controlla le attività
   pianificate esistenti tramite `cronjob_manage`.

Dai documenti trovati estrai subito: data dell'ultimo aggiornamento del
Registro, nominativo del DPO (se presente), elenco delle informative trovate e
fornitori già nominati art. 28.

## Fase 2: Restituzione immediata (3-5 righe)

Apri la prima risposta sintetizzando in 3-5 righe concrete cosa hai già trovato:

- documenti privacy già presenti nel Brain o negli archivi (Registro art. 30,
  informative, nomine DPA, policy cookie/IT) e loro data di aggiornamento;
- app già collegate (posta, archivi cloud, Entra ID, firma digitale);
- eventuali gap o scadenze subito evidenti (es. registro fermo da oltre un anno
  o assenza di informativa dipendenti).

Non nominare mai strumenti interni o file di sistema. Usa sempre le parole
dell'interfaccia di Nadia (**App**, **Azienda → Brain → Aggiungi fonte**,
**Modifica → Password**, **Attività pianificate**).

## Fase 3: Configurazione guidata solo per ciò che manca

Procedi **un passo alla volta**, massimo 3 domande brevi per turno:

1. **Fonti e strumenti mancanti**:
   - se la casella privacy (es. `privacy@...`), gli archivi documentali
     (SharePoint/OneDrive/Drive), Microsoft Entra ID (in sola lettura per
     verificare account e cessazioni) o la piattaforma di firma (Dropbox Sign /
     DocuSeal) non sono collegati, proponi di collegarli (oppure dalla sezione
     **App**);
   - se il fascicolo privacy sta in una cartella locale o di rete, spiega come
     aggiungerla in **Azienda → Brain → Aggiungi fonte** o accetta i documenti
     in chat;
   - se serve verificare un portale cookie/consensi con login, chiedi di salvare
     le credenziali in **Modifica → Password** (MAI in chat);
   - se l'azienda non usa app cloud, lavora subito con cartella locale, Excel ed
     email senza bloccarti.
2. **Governance e trattamenti chiave** (solo ciò che manca dai documenti, max 3
   domande per turno):
   - l'azienda ha nominato un DPO (o si appoggia a un consulente privacy/legale)?
     Chi approva informative, nomine e risposte ufficiali?
   - l'azienda tratta dati solo come Titolare o anche come Responsabile Esterno
     per conto di clienti B2B/PA?
   - sono presenti videosorveglianza, geolocalizzazione mezzi/dispositivi,
     marketing/newsletter, trattamenti di dati particolari (salute/biometria) o
     strumenti di intelligenza artificiale usati dai dipendenti?
3. **Canale di consegna**:
   - chiedi su quale canale vuole ricevere gli avvisi (canale Alveare, email o
     Telegram), ricordando che le segnalazioni di data breach richiedono un
     canale letto quotidianamente.

## Fase 4: Salvataggio mappa e avvio operativo

1. Salva `privacy/mappa.md` (`stato: completo` o `stato: parziale` con elenco
   gap aperti) e prepara `privacy/registro-violazioni.csv` e
   `privacy/registro-dsar.csv` se mancanti.
2. Mostra le tre **Attività pianificate** (in pausa all'avvio):
   - *Controllo richieste interessati e data breach aperti* (lun-ven 08:30);
   - *Revisione mensile nomine fornitori, informative e scadenze privacy*
     (giorno 1 del mese alle 09:00);
   - *Novità del Garante e conformità privacy della settimana* (mercoledì 09:00).
   Proponi quali attivare e imposta il canale scelto.
3. Proponi la prima azione concreta immediata: verifica dei gap principali sul
   Registro art. 30 o controllo delle nomine fornitori art. 28 mancanti.
