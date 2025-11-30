# Author: Pavlo Nykolyn
# Last modification date: 30/11/2025

"""
checks and notifies any modification that occurs to a file. All information needed
by the script is stored into a .json file
"""

import argparse
from platform import system
import json
from jsonschema import validate
from jsonschema.exceptions import ValidationError
from schemas.configuration import configuration
from watchdog.observers.polling import PollingObserver
from watchdog.utils.dirsnapshot import DirectorySnapshot
from watcher.modifiedHandler import ModifiedHandler
from parser.lineParser import LineParser
from utility.emailSender import EmailSender
from utility.logging.logger import Logger

aParser = argparse.ArgumentParser(prog='hunin',
                                  description='a file watcher')

options = ({'CLI-ID' : None,
            'Namespace-ID' : 'configuration_file_name',
            'description' : 'the name of the configuration file that is to be used'},
          )

aParser.add_argument(options[0]['Namespace-ID'],
                     action='store',
                     type=str,
                     help=options[0]['description'])

inputArguments = vars(aParser.parse_args())

aLogger = Logger()

pathSeparator = '/'
if system() == 'Windows' :
   pathSeparator = '\\'

configurationPath = 'configuration_files' + pathSeparator + inputArguments[options[0]['Namespace-ID']]
configurationDesc = open(configurationPath,
                         mode='r')
configurationData = json.load(configurationDesc)
try :
   validate(configurationData,
            schema=configuration)
except ValidationError as veInstance :
   aLogger.append(veInstance.message,
                  Logger.prefixes['err'],
                  f_ts=True)
else :
   fileName = configurationData['file-name']
   directory = configurationData['directory']
   # creating the target path
   targetPath = directory
   if directory[-1] == pathSeparator :
      targetPath += fileName
   else :
      targetPath += pathSeparator + fileName
   # creating the LineParser instance
   aLineParser = LineParser(configurationData['parser-data']['needle'],
                            configurationData['parser-data']['bookmark'],
                            aLogger=aLogger)
   # creating the EmailSender instance
   anEmailSender = None
   if 'email-data' in configurationData :
      anEmailSender = EmailSender(configurationData['email-data'],
                                  aLogger=aLogger)
   # status of the directory before the monitoring begins
   currentSnapshot = DirectorySnapshot(directory,
                                       recursive=False)
   # creating the ModifiedHandler instance
   aModifiedHandler = ModifiedHandler(directory,
                                      targetPath,
                                      currentSnapshot,
                                      aLineParser,
                                      anEmailSender,
                                      bookmarkRef=configurationData['parser-data']['bookmark-reference'],
                                      fOpenFile=configurationData['open-file'],
                                      aLogger=aLogger)
   # running the observer threead
   anObserver = PollingObserver(timeout=10.0)
   anObserver.schedule(aModifiedHandler,
                       directory,
                       recursive=True)
   anObserver.start()
   try :
      while anObserver.is_alive() :
         anObserver.join(timeout=10.0)
   finally :
      anObserver.stop()
      anObserver.join()
