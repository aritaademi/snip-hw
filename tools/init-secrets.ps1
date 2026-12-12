
# Generate two independent, cryptographically secure database passwords.
# Existing secrets are never overwritten.

$ErrorActionPreference = "Stop"

$secretsDirectory = Join-Path $PSScriptRoot "..\secrets"
$secretNames = @("links_db_password", "analytics_db_password")

# Create the directory if it does not exist.
New-Item -ItemType Directory -Force -Path $secretsDirectory | Out-Null

# Refuse to overwrite either existing secret.
$existingSecrets = @(
    foreach ($name in $secretNames) {
        $path = Join-Path $secretsDirectory $name
        if (Test-Path $path) {
            $name
        }
    }
)

if ($existingSecrets.Count -gt 0) {
    throw "Secret files already exist. No files were changed. Remove this check only after intentionally planning a database credential rotation."
}

$rng = [System.Security.Cryptography.RandomNumberGenerator]::Create()

try {
    foreach ($name in $secretNames) {
        $bytes = New-Object byte[] 32
        $rng.GetBytes($bytes)

        # Convert 32 random bytes into a 64-character hexadecimal password.
        $password = [BitConverter]::ToString($bytes).Replace("-", "").ToLowerInvariant()

        $path = Join-Path $secretsDirectory $name

        [System.IO.File]::WriteAllText(
            $path,
            $password,
            (New-Object System.Text.UTF8Encoding($false))
        )

        [Array]::Clear($bytes, 0, $bytes.Length)
        Write-Host "$name generated successfully."
    }
}
finally {
    $rng.Dispose()
}

Write-Host "Database secrets are ready. Keep the secrets directory private."
