# Fleet Fuel Management Module

An Odoo 13 extension for the Fleet module to manage vehicle fuel consumption and stations.

## ⛽ Features

- **Fuel Logging**: Track fuel entries per vehicle with date, quantity, and price.
- **Station Management**: Maintain a registry of fuel stations with location and fuel types.
- **Automated Calculations**: Total price calculated automatically based on liters and unit price.
- **Vehicle Extensions**: Added tank capacity and average consumption tracking to the standard Fleet Vehicle form.
- **Reference Tracking**: Automatic 'FUEL/XXXXX' reference generation for each log.

## 🛠 Prerequisites

This module depends on the standard Odoo **Fleet** module.

## 📖 Installation

1. Ensure the `fleet` module is installed in your Odoo instance.
2. Copy `fleet_fuel_management` to your addons directory.
3. Update the app list and install.

## 🔒 Security

- **Fleet Fuel / User**: Manage logs and stations.
- **Fleet Fuel / Manager**: Full control over fuel configurations.
