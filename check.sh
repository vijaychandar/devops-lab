#!/usr/bin/env bash
set -e
echo "User: $(whoami)"
echo "Git:  $(git --version)"
echo "Py:   $(python3 --version)"
echo "Env:  ${APP_ENV:-local}"
echo "Docker: $(docker --version)"
