#!/usr/bin/env python3
"""Load model config from YAML and launch vllm serve."""

import os
import sys
import yaml


def main():
    if len(sys.argv) < 2:
        print("Usage: load_config.py <config.yml> [extra_cli_args...]")
        sys.exit(1)

    config_path = sys.argv[1]
    extra_args = sys.argv[2:] if len(sys.argv) > 2 else []

    with open(config_path) as f:
        config = yaml.safe_load(f)

    model = config.get("model")
    if not model:
        print("ERROR: 'model' not set in config")
        sys.exit(1)

    cmd = ["vllm", "serve", model]

    for arg in config.get("args", []):
        if isinstance(arg, list):
            cmd.extend(arg)
        elif isinstance(arg, str):
            cmd.append(arg)

    cli_args_env = os.environ.get("CLI_ARGS", "")
    if cli_args_env:
        cmd.extend(cli_args_env.split())

    if extra_args:
        cmd.extend(extra_args)

    os.execvp(cmd[0], cmd)


if __name__ == "__main__":
    main()
