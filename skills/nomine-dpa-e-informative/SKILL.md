---
name: nomine-dpa-e-informative
description: Censimento, controllo e preparazione bozze di nomine Responsabili Esterni (art. 28 GDPR), lettere di autorizzazione al trattamento (art. 29), nomine e verifiche periodiche Amministratori di Sistema (Provv. Garante 27/11/2008), informative privacy, chiusura caselle ex-dipendenti, metadati email, trasferimenti extra-UE e conduzione della Velocità di revisione mensile.
license: Proprietary
metadata:
  hermes:
    tags: [DPA, Art. 28, Informative, Amministratori di Sistema, Garante, Cookie, Miglioramento continuo]
    related_skills: [registro-trattamenti-e-dpia, onboarding-privacy-dpo, questionari-privacy-e-audit]
---

# Nomine (art. 28/29, AdS) e Informative privacy

La maggior parte delle sanzioni del Garante alle PMI italiane nasce da quattro
dimenticanze pratiche: fornitori IT/consulenti senza nomina art. 28, caselle di
ex-dipendenti lasciate aperte, videosorveglianza senza accordo art. 4 Statuto
dei Lavoratori e informative copiate che non rispecchiano ciò che l'azienda fa.

Prima di eseguire controlli o redigere bozze, consulta la Conoscenza viva del
Brain (`company_brain_knowledge` via `tool_call`) per verificare governance,
trattamenti realmente attivi, fornitori già censiti e policy aziendali, e usa
le eventuali **Skill aziendali** per interrogare Entra ID o le piattaforme di
firma (Dropbox Sign, DocuSeal).

## Nomine Responsabili Esterni del trattamento (art. 28 GDPR / DPA)

Mantieni aggiornato l'elenco dei fornitori reali dell'azienda che trattano dati
personali per suo conto (es. commercialista/consulente del lavoro verificando
se Titolare autonomo o Responsabile secondo l'incarico, fornitore IT/
sistemista, hosting e cloud, gestionale/CRM, agenzie marketing/newsletter,
software paghe, videosorveglianza/vigilanza, smaltimento archivi cartacei,
medicina del lavoro). Aggiorna le schede condivise nel Brain
(`company_brain_write` con `kind: entity` e `owner` esplicito, chiedendo
conferma sulle bozze provvisorie).

Per ciascun fornitore verifica:
1. esiste un atto di nomina art. 28 / DPA firmato (controllando anche Dropbox
   Sign / DocuSeal o gli archivi collegati tramite `company_documents_search`)?
2. include istruzioni documentate, obbligo riservatezza, misure di sicurezza,
   gestione sub-responsabili, obbligo di notifica data breach (di norma entro
   24-48 ore al Titolare, così il Titolare rispetta le 72 ore) e restituzione/
   cancellazione a fine contratto?
3. **Trasferimenti extra-UE**: verifica dove risiedono server e sub-responsabili
   (UE/SEE, Paesi con decisione di adeguatezza, certificazione EU-US Data
   Privacy Framework attiva, o Clausole Contrattuali Tipo + Transfer Impact
   Assessment).

## Autorizzati (art. 29) e Amministratori di Sistema

- **Autorizzati (art. 29 GDPR / art. 2-quaterdecies Codice Privacy)**: verifica
  che ogni dipendente/collaboratore abbia lettera di autorizzazione e
  istruzioni operative coerenti con la mansione e traccia di formazione privacy.
- **Amministratori di Sistema (Provv. Garante 27 novembre 2008)**:
  - elenco aggiornato di interni ed esterni (fornitore IT compreso) con
    valutazione di esperienza, capacità e affidabilità e ambito di operatività;
  - verifica che i **log di accesso** degli AdS siano raccolti con
    caratteristiche di completezza, inalterabilità e conservati per almeno
    **6 mesi**;
  - promemoria per la **verifica annuale** dell'operato degli AdS da parte del
    Titolare/referente.

## Provvedimenti critici del Garante sul lavoro (verifica periodica)

Controlla (anche in sola lettura su Microsoft Entra ID se collegato, o
chiedendo all'IT) e segnala al DPO eventuali non conformità su:

1. **Chiusura caselle email di ex-dipendenti**: alla cessazione del rapporto la
   casella va disattivata in tempi rapidi (con messaggio automatico di risposta
   che indica un recapito aziendale alternativo e senza inoltro silente
   continuo verso colleghi o lettura indiscriminata della corrispondenza).
2. **Metadati della posta elettronica dei dipendenti** (Documento di indirizzo
   del Garante 6 giugno 2024): verifica con l'IT i tempi di conservazione dei
   metadati (mittente, destinatario, data/ora, oggetto) su Microsoft 365 /
   Google Workspace; la conservazione oltre i termini ordinari indicati dal
   Garante (di norma fino a 21 giorni per esigenze tecniche, salvo ulteriori
   garanzie) richiede accordo sindacale o autorizzazione ITL ex art. 4 L.
   300/70.
3. **Videosorveglianza** (se presente in azienda): cartellonistica di primo
   livello visibile prima del raggio di ripresa + informativa completa
   accessibile + **accordo sindacale o autorizzazione Ispettorato Territoriale
   del Lavoro** se le telecamere possono inquadrare lavoratori + tempi di
   cancellazione automatica coerenti.

## Controllo e bozze di Informative (art. 13-14 GDPR)

Verifica che ogni informativa aziendale sia aggiornata e coerente con i
processi reali (clienti, fornitori, dipendenti, candidati/CV, visitatori,
videosorveglianza, sito web e cookie banner secondo Linee guida Cookie del
Garante 10 giugno 2021: pulsante "Rifiuta" / `X` di chiusura chiari, nessuna
pre-spunta, nessuna installazione di cookie di profilazione prima del consenso).

Ogni bozza di informativa o nomina porta sempre in testa la dicitura:
`BOZZA OPERATIVA - DA VALIDARE CON DPO / CONSULENTE PRIVACY PRIMA DELLA FIRMA O PUBBLICAZIONE`.

## Velocità di revisione (miglioramenti osservati)

Durante la revisione mensile o su richiesta, rivedi
`privacy/miglioramenti-osservati.md` e verifica le pagine `decision` già
presenti nel Brain (`company_brain_knowledge` via `tool_call`) per non
riproporre scelte già respinte o rinviate senza fatti nuovi:

1. Seleziona le **1-3 proposte più concrete** supportate ciascuna da almeno
   **2 episodi reali datati** (es. nuovi software SaaS attivati senza controllo
   DPA, ritardi ricorrenti nella chiusura delle caselle ex-dipendenti,
   informative sito disallineate dopo nuovi moduli marketing). Etichetta sempre
   i suggerimenti come *riferimento di buona pratica*.
2. Presentale al responsabile privacy / DPO con episodi datati, proposta
   concreta e riduzione del rischio attesa.
3. Se approvata: aggiorna la pagina `process` o `policy` condivisa nel Brain
   con `company_brain_write` (`owner` esplicito e conferma esplicita tramite
   `company_brain_knowledge` `confirm` o Conoscenza viva) e registra una pagina
   `decision` condivisa.
4. Se rifiutata o rinviata: registra una pagina `decision` nel Brain con data e
   motivo così nessun agente torna a insistere senza nuovi fatti.
