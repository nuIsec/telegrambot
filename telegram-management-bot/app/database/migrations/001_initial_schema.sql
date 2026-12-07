-- Initial MySQL / MariaDB Schema for Telegram Management Bot
-- Enforces strict metadata-only persistence (no uploaded files, no extracted ID lists, no plaintext secrets).

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    telegram_user_id BIGINT NOT NULL UNIQUE,
    username VARCHAR(64) NULL,
    first_name VARCHAR(128) NOT NULL DEFAULT '',
    is_blocked TINYINT(1) NOT NULL DEFAULT 0,
    daily_job_quota INT NOT NULL DEFAULT 20,
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    last_active_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    INDEX ix_users_telegram_user_id (telegram_user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS telegram_accounts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    owner_telegram_id BIGINT NOT NULL UNIQUE,
    mtproto_user_id BIGINT NULL,
    display_label VARCHAR(128) NOT NULL DEFAULT '',
    masked_phone VARCHAR(32) NOT NULL DEFAULT '',
    encrypted_session TEXT NULL,
    connection_status VARCHAR(32) NOT NULL DEFAULT 'disconnected',
    last_error VARCHAR(255) NULL,
    connected_at DATETIME(6) NULL,
    updated_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    CONSTRAINT fk_accounts_user FOREIGN KEY (owner_telegram_id)
        REFERENCES users (telegram_user_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS user_settings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    owner_telegram_id BIGINT NOT NULL UNIQUE,
    operation_delay_seconds INT NOT NULL DEFAULT 5,
    batch_limit INT NOT NULL DEFAULT 15,
    notify_on_completion TINYINT(1) NOT NULL DEFAULT 1,
    strict_deduplication TINYINT(1) NOT NULL DEFAULT 1,
    updated_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    CONSTRAINT fk_settings_user FOREIGN KEY (owner_telegram_id)
        REFERENCES users (telegram_user_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS channels (
    id INT AUTO_INCREMENT PRIMARY KEY,
    owner_telegram_id BIGINT NOT NULL,
    channel_ref VARCHAR(128) NOT NULL,
    telegram_chat_id BIGINT NULL,
    title VARCHAR(255) NOT NULL DEFAULT '',
    can_invite_users TINYINT(1) NOT NULL DEFAULT 0,
    is_admin TINYINT(1) NOT NULL DEFAULT 0,
    is_selected TINYINT(1) NOT NULL DEFAULT 0,
    verified_at DATETIME(6) NULL,
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    UNIQUE KEY uq_owner_channel_ref (owner_telegram_id, channel_ref),
    INDEX ix_channels_owner_selected (owner_telegram_id, is_selected),
    CONSTRAINT fk_channels_user FOREIGN KEY (owner_telegram_id)
        REFERENCES users (telegram_user_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS jobs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    job_uid VARCHAR(36) NOT NULL UNIQUE,
    owner_telegram_id BIGINT NOT NULL,
    job_type ENUM('extraction', 'file_processing', 'invitation') NOT NULL,
    status ENUM('created', 'waiting', 'running', 'completed', 'partially_completed', 'failed', 'cancelled') NOT NULL DEFAULT 'created',
    target_label VARCHAR(128) NOT NULL DEFAULT '',
    progress_percent INT NOT NULL DEFAULT 0,
    error_summary VARCHAR(255) NULL,
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    completed_at DATETIME(6) NULL,
    INDEX ix_jobs_owner_status (owner_telegram_id, status),
    CONSTRAINT fk_jobs_user FOREIGN KEY (owner_telegram_id)
        REFERENCES users (telegram_user_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS job_results_summary (
    id INT AUTO_INCREMENT PRIMARY KEY,
    job_id INT NOT NULL UNIQUE,
    total_encountered INT NOT NULL DEFAULT 0,
    valid_count INT NOT NULL DEFAULT 0,
    duplicate_count INT NOT NULL DEFAULT 0,
    invalid_count INT NOT NULL DEFAULT 0,
    unavailable_count INT NOT NULL DEFAULT 0,
    invitations_sent INT NOT NULL DEFAULT 0,
    already_members INT NOT NULL DEFAULT 0,
    privacy_restricted INT NOT NULL DEFAULT 0,
    failed_count INT NOT NULL DEFAULT 0,
    CONSTRAINT fk_summary_job FOREIGN KEY (job_id)
        REFERENCES jobs (id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS admin_settings (
    id INT PRIMARY KEY DEFAULT 1,
    maintenance_mode TINYINT(1) NOT NULL DEFAULT 0,
    global_max_concurrent_jobs INT NOT NULL DEFAULT 3,
    updated_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS audit_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    actor_telegram_id BIGINT NOT NULL,
    action VARCHAR(64) NOT NULL,
    outcome VARCHAR(32) NOT NULL,
    detail VARCHAR(255) NOT NULL DEFAULT '',
    created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    INDEX ix_audit_actor (actor_telegram_id),
    INDEX ix_audit_action (action)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
