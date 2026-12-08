#!/usr/bin/env bash
set -euo pipefail
project_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "$project_dir"
if [[ ! -f .env ]]; then
  cp .env.example .env
  chmod 600 .env
  echo '.env yaratildi. Token, guruh va aloqa sozlamalarini kiriting.'
  exit 1
fi
python3 -m venv venv
venv/bin/python -m pip install -r requirements.txt
venv/bin/python -m compileall -q bot
mkdir -p runtime
cat > /etc/systemd/system/luxeulan.service <<EOF
[Unit]
Description=LUXE TAXI Telegram bot
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
WorkingDirectory=$project_dir
EnvironmentFile=$project_dir/.env
ExecStart=$project_dir/venv/bin/python -m bot.main
Restart=always
RestartSec=5
UMask=0077

[Install]
WantedBy=multi-user.target
EOF
systemctl daemon-reload
systemctl enable --now luxeulan.service
systemctl is-active luxeulan.service
