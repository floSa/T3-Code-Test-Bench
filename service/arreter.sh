#!/usr/bin/env bash
# Arrête T3 Code. Les fils et les réglages sont conservés.
cd "$(dirname "$0")/.."
service/compose.sh stop
