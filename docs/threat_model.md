# Threat Model

## Attacker Capabilities
- Attacker can measure power consumption during encryption
- Attacker knows the encryption algorithm
- Attacker does not know the secret key

## Attack Goal
To recover the secret AES key using power analysis techniques.

## Assumptions
- Device executes AES repeatedly
- Power leakage correlates with intermediate values
- Attacker has access to multiple power traces
