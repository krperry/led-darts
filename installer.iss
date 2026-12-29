; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{29BD7158-6C8D-5BD2-8ADA-6D52C37D6812}
AppName=LED Darts
AppVersion={#AppVersion}
AppVerName=LED Darts {#AppVersion}
DefaultDirName={autopf}\LED Darts
DefaultGroupName=LED Darts
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDDartsSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDDarts.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDDarts\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Darts"; Filename: "{app}\LEDDarts.exe"
Name: "{autodesktop}\LED Darts"; Filename: "{app}\LEDDarts.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDDarts.exe"; Description: "&Play LED Darts now"; Flags: nowait postinstall skipifsilent
