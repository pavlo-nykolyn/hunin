# Author: Pavlo Nykolyn
# Last modification date: 01/12/2025

"""
Defines the ModifiedHandler class, that deals with
modifications to a regular file within a given directory
"""

from watchdog.events import FileSystemEventHandler
from watchdog.utils.dirsnapshot import DirectorySnapshot, DirectorySnapshotDiff
from utility.logging.logger import Logger

class ModifiedHandler(FileSystemEventHandler) :

   def __init__(self,
                targetDirectory,
                targetPath,
                previousSnapshot,
                aLineParser,
                anEmailSender,
                bookmarkRef=0,
                fOpenFile=True,
                aLogger=None) :
      """
      ||**ATTRIBUTES**||
      targetDirectory -> target directory;
      targetPath -> a path that references a regular file placed within the root of the target directory and subject to event listening;
      previousSnapshot -> a previous snapshot (an instance of DirectorySnapshot) of the target directory status;
      aLineParser -> a LineParser instance;
      anEmailSender -> an EmailSender instance;
      bookmarkRef -> which bookmark is to be extracted;
      fOpenFile -> a boolean flag that either enables or disables the extraction of the target file content and its subsequent analysis;
      aLogger -> an instance of the Logger class
      """
      self.targetDirectory = targetDirectory
      self.targetPath = targetPath
      self.previousSnapshot = previousSnapshot
      self.aLineParser = aLineParser
      self.anEmailSender = anEmailSender
      self.bookmarkRef = bookmarkRef
      self.fOpenFile = fOpenFile
      self.aLogger = aLogger
      FileSystemEventHandler.__init__(self)

   def on_modified(self,
                   event) :
      """
      an extended handler that deals with a file modification by:
      - searching for specific patterns within a line;
      - requesting an e-mail dispatch to an external service;
      """
      currentSnapshot = DirectorySnapshot(self.targetDirectory,
                                          recursive=False)
      snapshotDiff = DirectorySnapshotDiff(currentSnapshot,
                                           self.previousSnapshot)
      self.previousSnapshot = currentSnapshot # updating the previous snapshot
      # on Linux, a modification is treated as a deletion followed by the creation of file that contains the modified content
      if ((self.targetPath in snapshotDiff.files_modified) or
          (self.targetPath in snapshotDiff.files_deleted and
           self.targetPath in snapshotDiff.files_created)) :
         if self.fOpenFile :
            fileDesc = open(self.targetPath,
                            mode='r')
            lines = list(fileDesc.readlines())
            extractedContent = self.aLineParser.parse(lines[-1],
                                                      bookmarkRef=self.bookmarkRef)
            if extractedContent :
               if self.anEmailSender :
                  self.anEmailSender.dispatch(extractedContent)
               if self.aLogger :
                  self.aLogger.append('extracted {} from {}'.format(extractedContent,
                                                                    self.targetPath),
                                      Logger.prefixes['inf'],
                                      f_ts=True,
                                      func_name=ModifiedHandler.on_modified.__qualname__,
                                      module_name=__name__)
         if self.aLogger :
            self.aLogger.append('{} modified'.format(self.targetPath),
                                Logger.prefixes['inf'],
                                f_ts=True,
                                func_name=ModifiedHandler.on_modified.__qualname__,
                                module_name=__name__)
            
