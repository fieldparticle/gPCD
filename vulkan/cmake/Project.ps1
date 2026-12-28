param(
    [Parameter(Mandatory)]
    [ValidateSet('Generate', 'Clean', 'CleanAll')]
    [string]$Action
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $root
$preset = 'vs2026-x64'
$build = Join-Path $root 'build'
$binary = Join-Path $build $preset
$cache = Join-Path $binary 'CMakeCache.txt'

function Find-ProjectCMake {
    $candidates = @(Get-Command cmake.exe -CommandType Application -ErrorAction SilentlyContinue |
        Select-Object -ExpandProperty Source)
    $vswhere = Join-Path ${env:ProgramFiles(x86)} 'Microsoft Visual Studio\Installer\vswhere.exe'
    if (Test-Path -LiteralPath $vswhere) {
        $candidates += @(& $vswhere -latest -products '*' -version '[18.0,19.0)' -find 'Common7\IDE\CommonExtensions\Microsoft\CMake\CMake\bin\cmake.exe')
    }
    foreach ($candidate in $candidates) {
        $version = & $candidate --version | Select-Object -First 1
        if ($version -match '^cmake version (\d+\.\d+\.\d+)' -and [version]$Matches[1] -ge [version]'4.2') {
            return $candidate
        }
    }
    throw 'CMake 4.2 or newer is required. Check PATH or Visual Studio CMake tools.'
}

function Assert-ProjectBuildTree([System.IO.FileSystemInfo]$Item) {
    # Check each directory before descending, including hidden junctions.
    if ($Item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
        throw "Refusing a link or junction: $($Item.FullName)"
    }
    if ($Item.PSIsContainer) {
        foreach ($child in Get-ChildItem -LiteralPath $Item.FullName -Force) {
            Assert-ProjectBuildTree $child
        }
    }
}

if ($Action -eq 'Generate') {
    $cmake = Find-ProjectCMake
    & $cmake --preset $preset
    exit $LASTEXITCODE
}

if (-not (Test-Path -LiteralPath $build)) {
    Write-Host 'No build tree to clean.'
    exit 0
}

$tree = Get-Item -LiteralPath $build -Force
if (-not $tree.PSIsContainer -or $tree.FullName -ne $build -or $tree.Parent.FullName -ne $root) {
    throw "Unexpected build directory: $build"
}
Assert-ProjectBuildTree $tree
$entries = @(Get-ChildItem -LiteralPath $build -Force)
if ($entries.Count) {
    if ($entries.Count -ne 1 -or $entries[0].FullName -ne $binary -or
        -not (Test-Path -LiteralPath $cache -PathType Leaf)) {
        throw "Unrecognized contents in $build. Inspect the directory before cleaning."
    }
    $settings = Get-Content -LiteralPath $cache
    if ($settings -notcontains 'CMAKE_PROJECT_NAME:STATIC=ParticleOnly' -or
        $settings -notcontains "CMAKE_HOME_DIRECTORY:INTERNAL=$($root.Replace('\','/'))" -or
        $settings -notcontains "CMAKE_CACHEFILE_DIR:INTERNAL=$($binary.Replace('\','/'))") {
        throw "The cache does not identify this ParticleOnly build: $cache"
    }
}

if ($Action -eq 'CleanAll') {
    Remove-Item -LiteralPath $build -Recurse -Force
    Write-Host "Removed $build"
} elseif ($entries.Count) {
    $cmake = Find-ProjectCMake
    foreach ($config in 'Debug', 'Release') {
        & $cmake --build $binary --config $config --target clean
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    }
}
