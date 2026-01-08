# Self-Healing SQL Agent

A demonstration of **Self-Optimizing AI Agents** using Microsoft's Agent Lightning framework.

This project implements an AI agent that **learns** to write valid SQLite queries by practicing against a real database schema. Instead of manual prompt engineering, the agent updates its own instructions based on execution feedback (Syntactic success vs. failure).

## The Problem
Text-to-SQL agents often:
1. "Hallucinate" table names.
2. Forget to join tables.
3. Write syntax that crashes.

## The Solution
We wrap the agent in a **Reinforcement Learning loop** (Agent Lightning). 
- If the SQL crashes -> **Penalty (0.0)**
- If the SQL runs but returns wrong data -> **Penalty (0.0)**
- If the SQL returns the correct answer -> **Reward (1.0)**

The `Trainer` automatically rewrites the system prompt to maximize this reward.

## Quick Start

### 1. Installation
```bash
pip install -r requirements.txt
```
