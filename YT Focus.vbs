Set WshShell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")
rootDir = fso.GetParentFolderName(WScript.ScriptFullName)
pythonw = rootDir & "\.venv\Scripts\pythonw.exe"
mainPy = rootDir & "\app\main.py"
WshShell.Run """" & pythonw & """ """ & mainPy & """", 0, False
