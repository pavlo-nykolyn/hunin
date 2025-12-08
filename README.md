# hunin

Un semplice programma utilizzabile per il monitoraggio delle modifiche apportate ad un file.
L'analisi del contenuto di quest'ultimo e l'invio di una mail di notifica, in corrispondenza
di una modifica, sono disponibili. Per l'invio della mail, ho ipotizzato che venga richiamato
un server HTTP tramite una POST. Sarà il server a eseguire la richiesta SMTP.

## Requisiti

Python 3 unito ai seguenti package:

- watchdog
- jsonschema
- requests

per semplificare l'installazione delle dipendenze, in *modules* è disponibile il file
*requirements.txt* che, li elenca e può essere utilizzato mediante pip:

```bash
pip3 install --requirement requirements.txt
```

in presenza di un server proxy, aggiungere l'apposita opzione:

```bash
pip3 install --proxy \<host\>:\<port\> --requirement requirements.txt
```

## Utilizzo

per avviare il programma, posizionarsi in *modules* ed invocare:

```bash
python3 hunin.py \<nome-file-configurazione\>
```

verrà generato un thread il cui funzionamento, allo stato attuale, può essere interrotto solo
con _Ctrl+C_;
il file di configurazione DEVE essere contenuto nella directory _configuration\_files_, da creare
in *modules*

## Formato del file di configurazione

La descrizione formale, mediante uno schema JSON, è definita all'interno di **schemas/configuration.py**.
Per semplicità, riporto un template di un file di configurazione:

{
   "file-name": \<nome-file\>,
   "directory": \<directory\>,
   "open-file": \<booleano\>,
   "parsed-data" : {"needle" : \<pattern-da-ricercare\>,
                    "bookmark": \<pattern-da-estrarre\>,
                    "bookmark-reference": \<indice-pattern\>
                   },
   "email-data" : {"recipient" : {"identifier" : \<identificatore-interno\>,
                                  "value" : \<valore\>
                                },
                   "subject" : {"identifier" : \<identificatore-interno\>,
                                "value" : \<valore\>
                               },
                   "message" : {"identifier" : \<identificatore-interno\>,
                                "value" : \<valore\>
                               },
                   "uri" : \<uri\>
                  }
}

- tutti i valori primitivi, eccezion fatta per _open-file_ e _bookmark-reference_, devono essere stringhe;
- _file-name_, _directory_ e _open-file_ sono obbligatori;
- _open-file_, se impostato a true, indica l'estrazione e l'analisi del contenuto del file monitorato;
- _parsed-data_ e _email-data_, se inutilizzati, non devono comparire nella configurazione;
- _needle_ e _bookmark_ devono essere espressioni regolari; _bookmark-reference_, invece, deve essere un'intero positivo (lo zero è incluso);
- _identifier_ è l'identificatore della rispettiva chiave nel corpo della POST.

### Diagrammi UML

[Diagramma delle classi](docs/hunin_class_diagram.drawio)
