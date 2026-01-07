# Asana RL Environment Seed Data Simulation

This project generates a highly realistic, research-backed dataset simulating a large company's usage of Asana for reinforcement learning environments.

## Overview
- Generates a SQLite database (`output/asana_simulation.sqlite`) containing plausible organizations, users, teams, projects, tasks, and related entities, reflecting the way real B2B SaaS companies use Asana.
- Modular code structure for scraping, randomization, and LLM-powered text generation.
- Fully documented schema and methodology.

## Setup & Usage

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Configure environment variables (see `.env.example`).
3. Run the seed data generation:
   ```bash
   python src/main.py
   ```

## Structure
```
├── README.md                  # This file
├── requirements.txt           # Python dependencies
├── schema.sql                 # Full database schema (DDL)
├── .env.example               # Example environment variables
├── src/
│   ├── main.py                # Entry point
│   ├── scrapers/              # External data fetchers
│   ├── generators/            # Data generation logic
│   ├── models/                # Data models (if any)
│   └── utils/                 # Helpers
├── prompts/                   # LLM prompt templates
└── output/
    └── asana_simulation.sqlite # Generated SQLite database
