# Author: Pavlo Nykolyn
# Last modification date: 30/11/2025

"""
JSON schema for the configuration data
"""

configuration = {
                 '$schema' : 'https://json-schema.org/draft/2020-12/schema',
                 'name' : 'Configurazione del watcher',
                 'description' : 'Descrive i dati necessari per la configurazione del watcher',
                 'type' : 'object',
                 'properties' : {
                    'file-name' : {
                       'name' : 'Nome del file',
                       'description' : 'identifica il file interessato dal monitoraggio',
                       'type' : 'string'
                    },
                    'directory' : {
                       'name' : 'Directory',
                       'description' : 'directory contenente il file monitorato',
                       'type' : 'string'
                    },
                    'open-file' : {
                       'name' : 'un flag booleano',
                       'description' : 'se alto, comporta l\'estrazione e l\'analisi del contenuto del file',
                       'type' : 'boolean'
                    },
                    'parser-data' : {
                       'name' : 'Dati del parser di una riga',
                       'description' : 'utilizzati durante il parsing di una riga del file monitorato',
                       'type' : 'object',
                       'properties' : {
                          'needle' : {
                             'name' : 'Needle',
                             'description' : 'l\'espressione regolare il cui match comporta l\'estrazione del contenuto di una riga',
                             'type' : 'string'
                          },
                          'bookmark' : {
                             'name' : 'Bookmark',
                             'description' : 'l\'espressione regolare il cui match risulta nel/i dato/i estratto/i',
                             'type' : 'string'
                          },
                          'bookmark-reference' : {
                             'name' : 'Riferimento di un bookmark',
                             'description' : 'un intero positivo che identifica la posizione (a partire da sinistra) del bookmark da estrarre',
                             'type' : 'integer',
                             'minimum' : 0
                          },
                       },
                       'additionalProperties' : False,
                       'required' : ['needle', 'bookmark', 'bookmark-reference']
                    },
                    'email-data' : {
                       'name' : 'Dati necessari al client di e-mail',
                       'description' : 'utilizzati per l\'invio della e-mail di notifica',
                       'type' : 'object',
                       'properties' : {
                          'message' : {
                             'name' : 'Messaggio',
                             'description' : 'il corpo della mail. Può contenere un singolo {} token che verrà sostituito con il bookmark estratto',
                             'type' : 'object',
                             'properties' : {
                                'identifier' : {
                                   'type' : 'string'
                                },
                                'value' : {
                                   'type' : 'string'
                                }
                             },
                             'additionalProperties' : False,
                             'required' : ['identifier', 'value']
                          },
                          'recipient' : {
                             'name' : 'Ricevente',
                             'description' : 'la mail del ricevente',
                             'type' : 'object',
                             'properties' : {
                                'identifier' : {
                                   'type' : 'string'
                                },
                                'value' : {
                                   'type' : 'string'
                                }
                             },
                             'additionalProperties' : False,
                             'required' : ['identifier', 'value']
                          },
                          'subject' : {
                             'name' : 'Oggetto',
                             'description' : 'l\'oggetto del messaggio',
                             'type' : 'object',
                             'properties' : {
                                'identifier' : {
                                   'type' : 'string'
                                },
                                'value' : {
                                   'type' : 'string'
                                }
                             },
                             'additionalProperties' : False,
                             'required' : ['identifier', 'value']
                          },
                          'uri' : {
                             'name' : 'URI',
                             'description' : 'la URI del client di posta elettronica (si ipotizza l\'uso di una POST)',
                             'type' : 'string'                             
                          }
                       },
                       'additionalProperties' : False,
                       'required' : ['URI', 'message', 'subject', 'recipient']
                    },
                 },
                 'additionalProperties' : False,
                 'required' : ['file-name', 'directory', 'open-file', 'parser-data']
                }
