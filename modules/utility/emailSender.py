# Author: Pavlo Nykolyn
# Last modification date: 30/11/2025

"""
Defines the EmailSender class. It can be used to dispatch
a simple e-mail message (no attachments) through an HTTP
server that uses an SMTP server
"""

import requests

class EmailSender :

   def __init__(emailData,
                aLogger=None) :
      """
      ||**ATTRIBUTES**||
      emailData -> collects data necessary to dispatch an e-mail (see the schema definition);
      aLogger -> an instance of the Logger class
      """
      self.emailData = emailData
      self.aLogger = aLogger

   def dispatch(self,
                token) :
      body = {emailData['receiver']['identifier'] : emailData['receiver']['value'],
              emailData['subject']['identifier'] : emailData['subject']['value'],
              emailData['message']['identifier'] : emailData['message']['value']
             }
      if token :
         body[emailData['message']['identifier']] = body[emailData['message']['identifier']].format(token)
      requests.post(emailData['uri'],
                    body)
      if self.aLogger :
         self.aLogger.append('e-mail sent to {}'.format(emailData['receiver']['value']),
                             Logger.prefixes['inf'],
                             f_ts=True,
                             func_name=ModifiedHandler.on_modified.__qualname__,
                             module_name=__name__)
