#!/bin/bash
set -e

CONFIG_FILE="${CONFIG_DIR:-/configs}/${MODEL_CONFIG:-default}.yml"

if [ ! -f "$CONFIG_FILE" ]; then
    echo "ERROR: Config file not found: $CONFIG_FILE"
    echo "Set MODEL_CONFIG to the filename without .yml extension"
    exit 1
fi

if ! python3 -c "import yaml" 2>/dev/null; then
    python3 -m pip install --quiet --break-system-packages pyyaml
fi

exec python3 /load_config.py "$CONFIG_FILE" "$@"
