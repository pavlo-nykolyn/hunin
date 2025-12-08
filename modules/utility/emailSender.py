# Author: Pavlo Nykolyn
# Last modification date: 01/12/2025

"""
Defines the EmailSender class. It can be used to dispatch
a simple e-mail message (no attachments) through an HTTP
server that uses an SMTP server
"""

import requests
from utility.logging.logger import Logger

class EmailSender :

   def __init__(self,
                emailData,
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
      body = {self.emailData['recipient']['identifier'] : self.emailData['recipient']['value'],
              self.emailData['subject']['identifier'] : self.emailData['subject']['value'],
              self.emailData['message']['identifier'] : self.emailData['message']['value']
             }
      if token :
         body[self.emailData['message']['identifier']] = body[self.emailData['message']['identifier']].format(token)
      requests.post(self.emailData['uri'],
                    body)
      if self.aLogger :
         self.aLogger.append('e-mail sent to {}'.format(self.emailData['recipient']['value']),
                             Logger.prefixes['inf'],
                             f_ts=True,
                             func_name=EmailSender.dispatch.__qualname__,
                             module_name=__name__)
