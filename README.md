# Automated Code Review Bot

## Problem Statement #4 Solution

An automated Python-based bot that analyzes Java code for violations of coding guidelines and best practices.

## Overview

This project implements an automated code review system that scans Java source files to identify common violations of Java coding standards. The bot uses regular expressions for pattern matching and provides actionable feedback to developers.

## Features

- Analyzes Java files for coding guideline violations
- Detects naming convention violations (packages, variables)
- Identifies null pointer risks and suggests Optional usage
- Checks for proper equals/hashCode implementation
- Provides detailed violation reports with line references
- Command-line interface for easy use

## Technology Stack

- **Python 3.11** - Core programming language
- **Regular Expressions (re module)** - Pattern matching for code analysis
- **File I/O operations** - Reading and processing Java files
- **Command-line interface** - User interaction

## Installation

### Prerequisites
- Python 3.11 or higher
- Java source files to analyze

### Setup
1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/code-review-bot.git
   cd code-review-bot
