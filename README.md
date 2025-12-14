# Mini SOC Lab - Linux Auth Log Detection

This project deminstrates a small Security Operations Center (SOC) style workflow.

## What this project does
- Collects and analyzes Linux authentication logs
- Detects:
  - Failed SSH login attempts (brute-force indicators)
  - Sudo usage
  - User creation and deletion events
- Generates a simple detection report using Python

## Technologies
- Ubuntu Linux
- Python 3
- Git
- Linux auth logs ('auth.log')

## Example output
The detection script summarizes suspicious activity such as failed logins and privilege usage.

## Purpose
Created to demonstrate practical security monitoring and log analysis skills as a new graduate in cybersecurity.
