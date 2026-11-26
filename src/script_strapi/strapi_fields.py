strapi_fields = {
    'amministrazione-trasparente-collaboraziones': {'datiFiscali': str, 'unitaAmministrativa': str, 'denominazione': str, 'oggettoIncarico': str, 'estremiAttoConferimentoIncarico': str, 'importoCompenso': str, 'incarichiAltrePA': str, 'retribuzioneDiRisultato': str, 'annoRiferimento': str, 'dataInizio': str, 'dataFine': str, 'publicationDate': str},
    'appuntamenti-storias': {'title': str, 'data': str, 'testo': str, 'linkUtili': str, 'publicationDate': str},
    'medaglies': {'title': str, 'grado': str, 'dataConcessione': str, 'dataLuogoNascita': str, 'dataLuogoMorte': str, 'dataLuogoFatto': str, 'motivazione': str, 'note': str, 'linkUtili': str, 'categoria_medaglieres': dict, 'publicationDate': str},
    'concorso-faqs': {'numero': int, 'titolo': str, 'risposta': str, 'domanda': str, 'richiedente': str, 'categoria_faqs': dict, 'publicationDate': str},
    'attis': {'title': str, 'titolo': str, 'cig': str, 'data': str, 'note': str, 'categoria_attis': dict, 'publicationDate': str},
    # VERIFICARE SE VIENE PASSATO IL CAMPO CATEGORIA-COCERS E IN CASO AGGIUNGERLO
    'comunicazioni-cocers': {'title': str, 'fonteTestoLibero': str, 'listaLink': str, 'fonte': str, 'contenuto': str, 'publicationDate': str},  
    'contattis': {'title': str, "telefono": str, 'sede': str, 'postaElettronicaCertificata': str, 'fax': str, 'email': str, 'publicationDate': str},
    'entis': {'title': str, 'filePrimoTrimestre': str, 'fileSecondoTrimestre': str, 'fileTerzoTrimestre': str, 'fileQuartoTrimestre': str, 'publicationDate': str},
    'appuntamentis': {'title': str, 'contenuto': str, 'comune': str, 'dataInizio': str, 'dataFine': str, 'ignoraDataFine': bool, 'publicationDate': str},
    'comunicati-stampas': {'title': str, 'comune': str, 'fontePrefisso': str, 'fonte': str, 'contenuto': str, 'scadenzaAutomatica': bool, 'publicationDate': str, 'regione': str},
    'amministrazione-trasparente-incarichi-dirigenzialis': { 'incarico': str, 'cognome': str, 'nome': str, 'compensiIncarico': str, 'indennita': str, 'rimborsi': str, 'emolumenti': str, 'grado': str, 'publicationDate': str},
    # VERIFICARE SE VIENE PASSATO IL CAMPO SLUG E IN CASO AGGIUNGERLO
    'gare-appaltos': {'title': str, 'anno': int, 'codiceCig': str, 'codiceUnivoco': str, 'idGara': str, 'dataInizio': str, 'dataScadenza': str, 'statoPostScadenza': str, 'descrizione': str, 'enteAppaltante': str, 
                      'oggettoProcedura': str, 'sceltaContraente': str, 'protocollo': str, 'fonte': str, 'fonteLista': str, 'listaLink': str, 'numero': int, 'importo': float, 'publicationDate': str},
    'ordini-giornos': {'title': str, 'comune': str, 'publicationDate': str},
    'amministrazione-trasparente-incarichi-conferitis': {'unitaAmministrativa': str, 'annoRiferimento': str, 'cognome': str, 'nome': str, 'qualifica': str, 'denominazioneSoggettoConferente': str, 'oggettoIncarico': str, 'dataInizio': str, 'dataFine': str, 'tipologiaIncarico': str, 'compenso': str, 'publicationDate': str},
    'paginas': {'title': str, 'ordineVisualizzazioneMenu': int, 'tipoLayout': str, 'pagina': dict},
    'concorso-provas':{'titoloProva': str, 'concorsis': dict, 'attivo': bool, 'azioneLink': str, 'descrizione': str, 'idGraduatoria': int},
    'concorso-novitas':{'titoloNovita': str, 'concorsis': dict, 'testo': str},
    'concorso-pubblico-proclamas':{'titoloProclamo': str, 'concorsis': dict,},
    'concorsis':{'numero': int, 'titolo': str, 'stato': str,'dataInizio': str, 'dataScadenzaDomanda': str, 'ruolo': str, 'mostraBoxPrenotaOnline': bool, 'tipologia': str, 'posti': str, 'sottotitolo': str, 'codiceConcorso': str, 'descrizione': str, 'listaLink': str, 'publicationDate': str},
    'prove':{'idGraduatoria': int, 'codiceConcorso': str}
}