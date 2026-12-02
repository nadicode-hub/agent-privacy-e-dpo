---
name: questionari-privacy-e-audit
description: Compilazione in bozza di questionari privacy, sicurezza e protezione dati inviati da clienti enterprise, pubbliche amministrazioni o DPO esterni (vendor assessment GDPR/NIS2/IA), basandosi esclusivamente su evidenze verificate nella Conoscenza viva e nei documenti del Brain ed evidenziando in modo trasparente i gap reali da decidere prima della firma.
license: Proprietary
metadata:
  hermes:
    tags: [Questionari, Vendor Assessment, Audit Privacy, DPO, Conformità]
    related_skills: [registro-trattamenti-e-dpia, nomine-dpa-e-informative, onboarding-privacy-dpo]
---

# Questionari privacy clienti e audit del DPO

I clienti enterprise, le banche e le pubbliche amministrazioni inviano spesso
questionari di 50-200 domande su GDPR, misure art. 32, sub-responsabili,
trasferimenti extra-UE, backup, NIS2 e uso dell'IA. Rispondere "Sì" a una
misura che l'azienda non ha espone a contestazioni contrattuali gravi.

## Regola d'oro: solo fatti verificati

1. **Cerca prima la prova**: per ogni domanda verifica nella Conoscenza viva
   del Brain (`company_brain_knowledge` via `tool_call`), nei documenti
   aziendali (`company_documents_search` via `tool_call`), nel Registro art.
   30, nelle policy IT e nei certificati (es. ISO 27001) quale evidenza reale
   supporta la risposta.
2. **Classifica ogni risposta in tre categorie**:
   - **Confermato con evidenza**: rispondi in modo chiaro e allega nella
     colonna note interne il documento e la data che lo provano (es. "Nomina
     DPO prot. 12/2025", "Elenco sub-responsabili rev. 03/2026").
   - **Parziale / In corso**: scrivi onestamente cosa è attivo oggi e cosa è
     pianificato, evitando formulazioni fuorvianti.
   - **Gap reale / Da decidere**: NON barrare mai "Sì". Segnala la domanda come
     `[DA DECIDERE CON DPO/IT]` spiegando cosa manca (es. "Nessun test di
     ripristino documentato negli ultimi 12 mesi" oppure "Sub-responsabile
     cloud USA senza TIA archiviato").
3. **Coerenza con il contratto**: confronta sempre le domande del questionario
   con il DPA (art. 28) proposto dal cliente: segnala clausole squilibrate (es.
   notifica data breach entro 12 ore irrealistica, divieto assoluto di
   sub-responsabili cloud, audit ispettivi senza preavviso o a spese del
   fornitore) così il legale o il DPO possano negoziarle prima della firma.

## Output consegnato alla persona responsabile

Salva la lavorazione in `privacy/questionari/<cliente>-<data>/` con due file:

1. **Bozza compilata** (nello stesso formato ricevuto: Excel, tabella o
   documento) pronta per la revisione, con intestazione chiara `BOZZA - DA
   APPROVARE PRIMA DELL'INVIO`.
2. **Scheda gap e decisioni (1 pagina)** per la direzione, l'IT e il DPO:
   - numero domande totali, quante coperte con prova, quante da confermare,
     quante con gap reale;
   - elenco puntuale delle decisioni da prendere prima di inviare il
     questionario al cliente;
   - elenco dei documenti allegabili subito (es. informativa, certificato ISO,
     elenco sub-responsabili, estratto misure tecniche art. 32).

Se le stesse lacune ricompaiono in più questionari cliente, annota in silenzio
gli episodi datati in `privacy/miglioramenti-osservati.md` per la revisione
periodica con DPO e direzione.

## Audit periodico del DPO

Usa lo stesso metodo quando il DPO esterno programma una verifica annuale:
raccogli in anticipo il fascicolo di evidenze (Registro art. 30 aggiornato,
elenco nomine art. 28 firmate, lettere autorizzati art. 29, registro AdS e log
6 mesi, registro violazioni e DSAR, informative vigenti, registro IA) e mostra
chiaramente alla direzione i punti già a posto, quelli da chiudere prima
dell'incontro e le eventuali proposte mature da
`privacy/miglioramenti-osservati.md`.
