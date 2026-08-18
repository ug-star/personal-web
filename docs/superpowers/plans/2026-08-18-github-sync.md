# GitHub 无翻墙同步 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (\`- [ ]\`) syntax for tracking.

**Goal:** Configure this project to keep Gitee as \`origin\` and push the same \`main\` history to a user-provided GitHub repository through GitHub SSH over port 443, without VPN or proxy software.

**Architecture:** Keep the existing Gitee remote unchanged. Add a separate \`github\` remote using an SSH URL, and configure local OpenSSH to connect to \`ssh.github.com\` on port 443. Authentication uses a local Ed25519 key whose public half is added to GitHub; no credential is stored in the repository.

**Tech Stack:** Git, OpenSSH, PowerShell, GitHub, Gitee.

**Spec:** \`docs/superpowers/specs/2026-08-18-github-sync-design.md\`

## Global Constraints

- Do not use VPN, proxy, or other circumvention tools.
- Keep \`origin\` pointing to the existing Gitee repository.
- Do not store passwords, access tokens, or private keys in the repository or command history.
- Do not change existing project code or deployment configuration.
- Check \`.env\`, SSH keys, tokens, local database files, and other sensitive files before the first GitHub push.
- If GitHub is temporarily unavailable, Gitee remains the usable backup and GitHub can be synchronized later.

---

### Task 1: Verify repository hygiene and current remotes

**Files:**

- Read: \`.gitignore\`
- Read: \`.dockerignore\`
- Read: \`.git/config\` through Git commands only

**Interfaces:**

- Consumes: current working tree and tracked-file list.
- Produces: a clean-tree check and confirmation that \`origin\` still points to Gitee.

- [ ] **Step 1: Confirm the worktree is clean and inspect remotes**

\`\`\`powershell
git status --short --branch
git remote -v
git branch --show-current
\`\`\`

Expected: branch is \`main\`, no unexpected file changes, and \`origin\` remains the existing Gitee URL.

- [ ] **Step 2: Check tracked files for sensitive material**

\`\`\`powershell
git ls-files | Select-String -Pattern '(^|/)(\\.env|\\.ssh|id_ed25519|id_rsa|.*\\.pem|.*\\.key)$|(^|/)db\\.sqlite3$'
\`\`\`

Expected: no output. If output appears, stop before pushing and remove the sensitive file from tracking only after confirming it is not required by the deployment.

- [ ] **Step 3: Confirm ignore rules cover local secrets and generated data**

\`\`\`powershell
Get-Content .gitignore
\`\`\`

Expected: \`.env\`, \`db.sqlite3\`, media/static output, and log files remain ignored.

- [ ] **Step 4: Commit only if a tracked ignore-rule correction is required**

\`\`\`powershell
git add .gitignore
git -c user.name="Student" -c user.email="student@example.com" commit -m "chore: protect local secrets from Git"
\`\`\`

Run this only when Task 1 finds a real missing ignore rule and the file has been corrected; otherwise make no project commit.

### Task 2: Create or select a local GitHub SSH identity

**Files:**

- Create outside the repository if absent: \`%USERPROFILE%\\.ssh\\id_ed25519_github\` and its \`.pub\` file.
- Modify outside the repository only if needed: \`%USERPROFILE%\\.ssh\\config\`.

**Interfaces:**

- Consumes: Windows OpenSSH and the existing successful \`ssh.github.com:443\` network path.
- Produces: a local private key and a public key ready to add to the GitHub account.

- [ ] **Step 1: Check for an existing dedicated key without printing private material**

\`\`\`powershell
$keyPath = Join-Path $env:USERPROFILE '.ssh\\id_ed25519_github'
Test-Path $keyPath
Test-Path ($keyPath + '.pub')
\`\`\`

Expected: either both files exist or both are absent.

- [ ] **Step 2: Generate a dedicated key only when it is absent**

\`\`\`powershell
$sshDir = Join-Path $env:USERPROFILE '.ssh'
$keyPath = Join-Path $sshDir 'id_ed25519_github'
New-Item -ItemType Directory -Force $sshDir | Out-Null
ssh-keygen -t ed25519 -C 'github-sync' -f $keyPath
\`\`\`

When prompted, use a passphrase if desired; never paste the private key into chat or into the repository.

- [ ] **Step 3: Display only the public key for manual GitHub account setup**

\`\`\`powershell
Get-Content ($keyPath + '.pub')
\`\`\`

Expected: one line beginning with \`ssh-ed25519\`. Add that line in GitHub under Settings → SSH and GPG keys → New SSH key, then return to continue.

- [ ] **Step 4: Add a host alias that forces SSH over port 443**

\`\`\`text
Host github.com
    HostName ssh.github.com
    Port 443
    User git
    IdentityFile ~/.ssh/id_ed25519_github
    IdentitiesOnly yes
\`\`\`

Append or update only the \`Host github.com\` block in the user SSH config; preserve unrelated host entries.

### Task 3: Authenticate and configure the GitHub remote

**Files:**

- Modify: local \`.git/config\` through \`git remote\` and \`git config\` commands.
- Do not modify tracked project files.

**Interfaces:**

- Consumes: the public key added to GitHub and the GitHub repository SSH URL entered by the user.
- Produces: authenticated \`github\` remote and a Git SSH command that uses port 443.

- [ ] **Step 1: Verify GitHub SSH authentication**

\`\`\`powershell
ssh -T git@github.com
\`\`\`

Expected: GitHub identifies the account and says shell access is not provided. A \`Permission denied (publickey)\` result means the public key has not been added or the wrong key is selected; stop and correct that before proceeding.

- [ ] **Step 2: Read and validate the GitHub repository SSH URL**

\`\`\`powershell
$githubSshUrl = Read-Host 'Enter the GitHub SSH URL, for example git@github.com:account/repository.git'
if ($githubSshUrl -notmatch '^git@github\\.com:[^/\\s]+/[^/\\s]+(?:\\.git)?$') { throw 'The value must be a GitHub SSH repository URL.' }
\`\`\`

Expected: a URL in the form \`git@github.com:account/repository.git\`.

- [ ] **Step 3: Add or update only the \`github\` remote**

\`\`\`powershell
if ((git remote) -contains 'github') {
    git remote set-url github $githubSshUrl
} else {
    git remote add github $githubSshUrl
}
git remote -v
\`\`\`

Expected: \`origin\` still points to Gitee, and \`github\` points to the user-provided GitHub repository.

### Task 4: Push and verify both repository paths

**Files:**

- Modify: remote GitHub repository history by pushing the existing \`main\` branch.
- Read: local Git status and remote refs.

**Interfaces:**

- Consumes: configured \`origin\` and authenticated \`github\` remotes.
- Produces: matching \`main\` branch history on GitHub and a verified local tracking state.

- [ ] **Step 1: Read the GitHub remote before pushing**

\`\`\`powershell
git ls-remote github HEAD refs/heads/main
\`\`\`

Expected: either an empty result for a new repository or the existing \`main\` reference. If the GitHub repository contains unrelated history, stop and resolve that explicitly; do not force-push.

- [ ] **Step 2: Push the existing local \`main\` branch to GitHub**

\`\`\`powershell
git push -u github main
\`\`\`

Expected: GitHub accepts the push without \`Permission denied\`, \`repository not found\`, or branch protection errors.

- [ ] **Step 3: Confirm the pushed commit matches local \`HEAD\`**

\`\`\`powershell
$localHead = git rev-parse HEAD
$remoteHead = git ls-remote github refs/heads/main | ForEach-Object { ($_ -split '\\s+')[0] }
if ($localHead -ne $remoteHead) { throw 'GitHub main does not match local HEAD.' }
$localHead
\`\`\`

Expected: one identical commit hash is printed.

- [ ] **Step 4: Verify the final local state**

\`\`\`powershell
git status --short --branch
git remote -v
\`\`\`

Expected: no unintended worktree changes; \`origin\` remains Gitee; \`github\` is configured; the current branch tracks \`github/main\`.

- [ ] **Step 5: Check that no configuration secrets are staged**

\`\`\`powershell
git status --short
\`\`\`

Expected: no configuration secrets or generated files are staged. Remote configuration lives in \`.git/config\` and is intentionally not committed.

## Self-Review Checklist

- Spec coverage: the plan preserves Gitee, uses SSH over 443, protects sensitive files, handles GitHub unavailability, and verifies the pushed history.
- Placeholder scan: no unresolved implementation marker is present; the repository URL is collected interactively because it is account-specific.
- Scope: no project code, deployment code, or dependency changes are required.
