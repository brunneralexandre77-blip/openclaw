# VPN Setup for Binance API Access

## Problem
Binance.com blocks API access from server's geographic region.
Error: "Service unavailable from a restricted location"

## Solution
Configure VPN routing through European endpoint to access Binance API.

## Requirements
- European VPN endpoint (Switzerland/Germany/Netherlands)
- Route Binance API traffic through VPN
- Keep other traffic direct

## Options

### Option 1: OpenVPN
- Install OpenVPN client
- Connect to EU VPN server
- Configure split tunneling (Binance only)

### Option 2: WireGuard
- Lighter, faster than OpenVPN
- Good for automated systems
- Need EU endpoint

### Option 3: SOCKS5 Proxy
- Simpler than full VPN
- Application-level routing
- May work for Binance API

## Starting with Option 3 (fastest)
Testing SOCKS5 proxy first, then VPN if needed.

Status: In Progress
Started: 2026-02-10 11:52 UTC
ETA: 30 minutes
