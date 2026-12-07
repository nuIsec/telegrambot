# Bot Command Reference

## User Commands

| Command | Handler | Behavior |
| :--- | :--- | :--- |
| `/start` | `start.cmd_start` | Clears active wizard state and displays the main interactive inline menu. |
| `/help` | `help.cmd_help` | Displays full command guide and privacy/consent compliance rules. |
| `/account` | `account.cmd_account` | Displays linked MTProto status, masked phone, encryption status, and portal link actions. |
| `/extract` | `extraction.cmd_extract` | Opens authorized group/channel participant extraction controls (RAM-only). |
| `/files` | `file_processing.cmd_files` | Opens strict in-memory `.csv` / `.txt` upload and RAM buffer status panel. |
| `/channels` | `channels.cmd_channels` | Lists owned channels, verifies admin/invite permissions, and selects active destination. |
| `/jobs` | `jobs.cmd_jobs` | Lists active, completed, and failed jobs with summary inspection and cancellation. |
| `/settings` | `settings.cmd_settings` | Adjusts safe operation delay, bounded batch cap, completion alerts, and deduplication. |
| `/status` | `start.cmd_status` | Summarizes connected account state, selected channel, RAM ID count, and active jobs. |
| `/cancel` | `start.cmd_cancel` | Aborts any active wizard state and immediately purges the user's transient RAM buffer. |

## Administrator Commands (`ADMIN_ID` Only)

Every admin command independently verifies `actor.telegram_user_id == settings.admin_id`.

| Command | Handler | Behavior |
| :--- | :--- | :--- |
| `/admin` | `admin.cmd_admin` | Opens the interactive Administrator Dashboard with overview, health, and controls. |
| `/users` | `admin.cmd_users` | Lists registered users and their suspension status. |
| `/stats` | `admin.cmd_stats` | Displays aggregate user, job, and database status metrics. |
| `/health` | `admin.cmd_health` | Executes a live database ping and displays active worker/error counts. |
| `/maintenance` | `admin.cmd_maintenance` | Toggles global maintenance mode (non-admins are gated out while enabled). |
| `/ban <user_id>` | `admin.cmd_ban` | Suspends the specified user's workspace access. |
| `/unban <user_id>` | `admin.cmd_unban` | Restores a suspended user's workspace access. |
| `/broadcast <text>` | `admin.cmd_broadcast` | Prepares a compliant system announcement for active registered users. |
