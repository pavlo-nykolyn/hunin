# Author: Pavlo Nykolyn
# Last modification date: 30/11/2025

"""
Defines the LineParser class. It provides behaviour whenever
a line extracted from a stream is to be parsed
"""

import re
from utility.logging.logger import Logger

class LineParser :

   def __init__(self,
                needle,
                bookmark,
                aLogger=None) :
      """
      ||**ATTRIBUTES**||
      needle -> what is to be found;
      bookmark -> what needs to be extracted;
      aLogger -> an instance of the Logger class
      """
      self.needle = re.compile(needle)
      self.bookmark = re.compile(bookmark)
      self.aLogger = aLogger

   def parse(self,
             line,
             bookmarkRef=0) :
      """
      a bookmark may appear multiple times:
      bookmarkRef -> which bookmark is to be selected (the default one is the leftmost one);
      returns the bookmark
      """
      found = self.needle.match(line)
      extractedSequence = ''
      if found :
         if self.aLogger :
            self.aLogger.append('the line [{}] contains the needle'.format(line),
                                Logger.prefixes['inf'],
                                f_ts=True,
                                func_name=LineParser.parse.__qualname__,
                                module_name=__name__)
         bookmarks = self.bookmark.findall(line)
         if bookmarks :
            if self.aLogger :
               self.aLogger.append('the line [{}] contains at least one bookmark'.format(line),
                                   Logger.prefixes['inf'],
                                   f_ts=True,
                                   func_name=LineParser.parse.__qualname__,
                                   module_name=__name__)
            extractedSequence = bookmarks[bookmarkRef]
      return extractedSequence
