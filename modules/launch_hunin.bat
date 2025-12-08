@echo off
rem the first argument of the command is to be the name of a configuration file found within configuration_files
cd %SystemDrive%\hunin\modules
py.exe hunin.py %1
