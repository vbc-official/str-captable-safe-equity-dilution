<#
.SYNOPSIS
PowerShell runner for standalone skill repository str-captable-safe-equity-dilution.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/str-captable-safe-equity-dilution'
)

$ErrorActionPreference = 'Stop'
$SkillId = '382'
$SkillSlug = 'str-captable-safe-equity-dilution'
$RepoUrl = 'https://github.com/vbc-official/str-captable-safe-equity-dilution.git'

$RequiredInputs = @(
    @{ Field = 'Current Cap Table'; Detail = 'Existing common shares, issued options, and unallocated option pool shares.' },
    @{ Field = 'Outstanding Convertibles'; Detail = 'Principal, valuation cap, discount %, and pre/post-money type for each SAFE or note.' },
    @{ Field = 'New Round Terms'; Detail = 'Pre-money valuation, new investment amount, and target post-money unallocated option pool %.' },
    @{ Field = 'Pro-Rata & Liquidation Terms'; Detail = 'Any investor pro-rata rights, accrued note interest, or non-standard preferences.' }
)
$Checklist = @(
    'Pre-round and post-round pro-forma cap table model',
    'SAFE and convertible note conversion waterfall schedule',
    'Option pool top-up and effective pre-money valuation calculation',
    'Founder dilution sensitivity table across valuation scenarios'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Modeling Cap Tables, SAFEs, Priced Rounds, and Option Pool Dilution'
            Category = 'Startup, SaaS & Business Finance'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
