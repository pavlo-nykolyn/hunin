# Author: Pavlo Nykolyn
# Last modification date: 13/11/2025

"""
collects functions that generate time-stamp
data
"""

from datetime import datetime

# available formats
time_stamp_formats = ('%d-%m-%Y %H:%M:%S',
                      '%d-%m-%Y %H:%M:%S.%f',
                     )

def generate_current_ts(ts_format=time_stamp_formats[0],
                        timezone=None) :
   """
   generates the current time-stamp (the default behaviour is to
   use the local time reference)
   """
   dt = datetime.now(tz=timezone)
   return dt.strftime(ts_format)
