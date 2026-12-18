<#
.SYNOPSIS
PowerShell runner for standalone skill repository web-react-component-architecture.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/web-react-component-architecture'
)

$ErrorActionPreference = 'Stop'
$SkillId = '001'
$SkillSlug = 'web-react-component-architecture'
$RepoUrl = 'https://github.com/vbc-official/web-react-component-architecture.git'

$RequiredInputs = @(
    @{ Field = 'Target Component or Feature'; Detail = 'File paths, component tree diagram, or feature specification describing the UI surface to architect.' },
    @{ Field = 'React & TypeScript Version'; Detail = 'Target React version (e.g., React 18 or 19) and whether Server Components or Client Components are used.' },
    @{ Field = 'State & Data Sources'; Detail = 'Where state originates (URL params, server cache, local UI state, or form state) and which components mutate it.' },
    @{ Field = 'Customization Requirements'; Detail = 'Known layout variants, theming hooks, accessibility roles, and extension points required by consumers.' }
)
$Checklist = @(
    'Refactored or newly designed component module hierarchy with clear file boundaries.',
    'Strict TypeScript prop interfaces and discriminated unions with JSDoc comments on public APIs.',
    'Unit and component tests covering compound subcomponent wiring, edge variants, and error guards.',
    'Verified zero unnecessary subtree re-renders on primary user interactions.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'React Component Architecture and Composition Patterns'
            Category = 'Frontend & Web Engineering'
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
