# Launch your cosmic GitHub profile

This kit is designed for **github.com/almostcoderr**. It uses a public profile README, original artwork, locally stored graphics, a Python telemetry renderer and a daily contribution animation powered by Platane/snk.

## 1 — Create the profile repository

1. Sign into GitHub as **almostcoderr**.
2. Open https://github.com/new.
3. Name the repository exactly `almostcoderr`.
4. Choose **Public**, enable **Add a README file**, then create it.

If the repository already exists, use it instead. Back up your previous README and any files you want to keep before replacing them.

GitHub only displays this special README on your personal profile when the username and public repository name match and a non-empty root `README.md` exists.

## 2 — Install the files (recommended: Git)

Extract the ZIP. In the extracted folder, you should see:

```text
README.md
SETUP.md
assets/
scripts/
.github/
  workflows/
    refresh-orbit.yml
```

The `.github` folder is important: it contains the workflow. Hidden folders may need to be shown in your file explorer.

On Windows, open PowerShell in your preferred working directory and run:

```powershell
git clone https://github.com/almostcoderr/almostcoderr.git
cd almostcoderr
```

Copy the extracted `README.md`, `assets`, `scripts` and `.github` folder into this cloned repository (replace the starter README; preserve unrelated files). Do not copy the outer extracted folder itself into the repo. The setup file is documentation and can be kept locally.

Then run:

```powershell
git add README.md assets scripts .github
git status
git commit -m "Launch cosmic developer profile"
git push
```

If Git asks you to sign in, follow GitHub's authentication prompt. Read Git's status before committing; ensure these are the intended files and there are no secrets. If the repo already has important files under these directories, merge changes carefully instead of overwriting them.

Without Git, GitHub's web editor can create/upload files individually at the exact paths listed above. Verify that the hidden `.github/workflows` path is present.

## 3 — Start the animation

1. Visit https://github.com/almostcoderr/almostcoderr/actions.
2. If prompted, enable GitHub Actions.
3. Select **Refresh cosmic profile**.
4. Click **Run workflow**, select the default branch, and run.
5. Wait for the workflow to complete successfully, then refresh your profile.

The scheduled job runs daily at 06:17 UTC (11:47 AM IST) and can also be triggered manually. GitHub may delay scheduled runs or disable them on inactive public repositories; rerun manually if needed. The workflow uses GitHub's built-in token and does not require creating a personal access token. Only three generated SVG files are committed by the bot.

### If the workflow fails

- **Workflow missing:** Confirm that `.github/workflows/refresh-orbit.yml` is on the default branch.
- **Permission denied:** Check the repo's **Settings → Actions → General** settings, confirm Actions is allowed and that the workflow's requested `contents: write` permission is permitted. If a protection rule blocks direct pushes, allow the workflow bot using your repository's rules or change the publishing strategy rather than disabling unrelated protections.
- **Third-party action blocked:** Permit the pinned Platane/snk action according to your repository policy, or leave the contribution placeholder until supported.
- **API error:** Check the job's log and retry. Do not paste tokens into the README.
- **Animation not yet visible:** Wait for the successful run's asset commit to finish and refresh the profile. GitHub's image cache may take time to update.
- For the first run, the README displays genuine initialization graphics rather than fake contribution numbers.

## 4 — Make it yours

- Open `README.md` and review the personal details and achievements. Adjust the learning stack when your skills evolve.
- Add your exact LeetCode, Codeforces and CodeChef profile URLs if you want direct links. They were not supplied, so this kit does not guess them.
- Replace the generic repository link with two to four verified project links once you have chosen your strongest repositories.
- Pin up to six repositories on your GitHub profile; prioritize original projects, clean documentation and working demos.
- The header image and mission graphic are local. Skill/social badges use Shields.io URLs; if they are unavailable, the badge alt text still identifies the technologies.
- The telemetry displays public repositories only. The original-project count and stars exclude forks and the username-matching profile repository. The contribution animation reflects the calendar returned by GitHub for your account and its visibility settings.
- The profile repo is public. Avoid putting your address, phone number, personal email, access tokens or private project details in it.

## What the files do

| File | Purpose |
|---|---|
| `README.md` | Your actual GitHub profile content |
| `assets/cosmic-banner.png` | Original cosmic profile banner |
| `assets/mission.svg` | Animated orbital mission graphic |
| `assets/telemetry.svg` | Public GitHub telemetry, generated daily |
| `assets/contribution-dark.svg` | Contribution animation for dark theme |
| `assets/contribution-light.svg` | Contribution animation for light theme |
| `scripts/refresh_telemetry.py` | Fetch public GitHub data, render statistics |
| `.github/workflows/refresh-orbit.yml` | Daily/one-click workflow; pinned action versions |

## References

- GitHub profile README setup: https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme
- Contribution animation engine: https://github.com/Platane/snk
- Built-in workflow token: https://docs.github.com/en/actions/tutorials/authenticate-with-github_token

The files are ready to install, but the live workflow cannot be validated until it is run inside your GitHub repository.
