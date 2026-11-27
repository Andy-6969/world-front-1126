param([string]$Out = "entry.png")
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$chrome = "C:\Program Files\Google\Chrome\Application\chrome.exe"
if (-not $env:NE_DIR) { $env:NE_DIR = Split-Path -Parent $root }
$page = Join-Path $root "out\front.html"
$render = Join-Path $root "out\render-2x.png"
$profile = Join-Path $env:TEMP "world-front-1126-chrome"
python (Join-Path $PSScriptRoot "build.py")
if ($LASTEXITCODE -ne 0) { throw "Layout generation failed" }
$url = [Uri]::new($page).AbsoluteUri
$chromeArgs = @("--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
    "--user-data-dir=`"$profile`"", "--force-device-scale-factor=2", "--window-size=1024,1024",
    "--virtual-time-budget=2000", "--screenshot=`"$render`"", "`"$url`"")
$browserProcess = Start-Process -FilePath $chrome -ArgumentList $chromeArgs -WindowStyle Hidden -Wait -PassThru
if ($browserProcess.ExitCode -ne 0) { throw "Chrome render failed" }
python (Join-Path $PSScriptRoot "shrink.py") $render (Join-Path $root $Out)
if ($LASTEXITCODE -ne 0) { throw "PNG export failed" }
