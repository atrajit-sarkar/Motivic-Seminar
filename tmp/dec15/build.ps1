param([int]$Pass=2)
$ErrorActionPreference='Stop'
$rootDir=(Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$editionBuild=(Resolve-Path (Join-Path $PSScriptRoot 'build')).Path
. (Join-Path $rootDir 'tmp/master-engine/env.ps1')
Set-Location -LiteralPath (Join-Path $rootDir 'Seminar-Notes')
$texApp='C:\Users\atraj\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe'
$formatFile=Join-Path $rootDir 'tmp/master-engine/data/miktex/data/le/pdftex/pdflatex.fmt'
[System.IO.File]::SetLastWriteTimeUtc($formatFile,[DateTime]::UtcNow)
& $texApp --miktex-disable-maintenance --miktex-disable-diagnose -disable-installer -interaction=nonstopmode -halt-on-error "-output-directory=$editionBuild" motivic-seminar.tex 2>&1 | Out-File -Encoding utf8 -FilePath "$editionBuild/pass$Pass.txt"
$texExit=$LASTEXITCODE
Get-Content "$editionBuild/pass$Pass.txt" -Tail 5
exit $texExit

