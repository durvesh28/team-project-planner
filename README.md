🗂️ Team Project Planner
 Overview

This project implements a backend-only Team Project Planner using Python.
It provides APIs (as Python methods) for managing:

Users

Teams

Project Boards

Tasks within Boards

The system uses local file-based persistence and communicates exclusively through JSON strings, as defined in the provided base interfaces.

There is no UI and no web server — the focus is on clean backend design, abstractions, and correctness.

Key Features
User Management

Create users with unique usernames

List all users

Describe a user

Update user display name (username is immutable)

Fetch teams a user belongs to

Team Management

Create teams with a valid admin

Enforce unique team names

Add and remove users (max 50 per request)

Prevent admin removal

List users in a team

Project Board & Task Management

Create boards per team

Enforce unique board names per team

Add tasks only to OPEN boards

Enforce unique task titles per board

Task lifecycle: OPEN → IN_PROGRESS → COMPLETE

Close boards only when all tasks are COMPLETE

Export board details to a readable .txt file

Project Structure
team_project_planner/
│
├── impl/
│   ├── user_api.py
│   ├── team_api.py
│   └── project_board_api.py
│
├── utils/
│   ├── file_manager.py
│   ├── validators.py
│   └── exceptions.py
│
├── db/          # Created automatically at runtime (not committed)
├── out/         # Board export output
│
├── user_base.py
├── team_base.py
├── project_board_base.py
├── test_all_apis.py
├── requirements.txt
└── README.md

Design Decisions & Rationale
1. File-Based Persistence

Data is stored in JSON files under the db/ directory

Files are created lazily at runtime

No manual database setup is required

Why JSON?

Human-readable

Easy debugging

Native Python support

Suitable for local persistence

2. No External Libraries

This project uses only Python’s standard library.

Reasoning:

The assignment does not require a web framework or database engine

Avoids over-engineering

Keeps the solution simple, portable, and easy to evaluate

Demonstrates understanding of core backend principles

3. Clean Abstractions

Base classes define contracts (not modified)

Concrete implementations are separated into impl/

Common logic is centralized in utils/

APIs never expose file system details

Error Handling

Custom exceptions are used for clarity and correctness:

InvalidInputException

NotFoundException

ConflictException

PermissionException

Invalid inputs raise exceptions instead of returning error JSON, as expected in backend systems.

Assumptions Made

The following assumptions were made where requirements were implicit:

A team admin must always be a team member

A team admin cannot be removed from the team

Task status transitions are linear

Boards can only be closed when all tasks are COMPLETE

Board export is generated as a text file

Persistence is single-process (no concurrent access handling)

All assumptions are documented and justified.

How to Run & Test
Requirements

Python 3.10+

No external dependencies required.

Run Comprehensive Tests
python test_all_apis.py


This script:

Tests all APIs

Covers all constraints

Validates failure cases

Generates DB files automatically

Exports board output to out/

Runtime Artifacts

The following are created automatically during execution and are not be included in submission:

db/ directory and JSON files

out/ exported files

Evaluation Readiness

This implementation focuses on:

Correctness and completeness of use cases

Clean, modular code

Clear abstractions

Constraint enforcement

Edge case handling

Readable documentation

The solution is intentionally simple, extensible, and interview-friendly.

Possible Improvements

Given more time or production requirements:

Replace file storage with a database

Add authentication & authorization

Add concurrency handling

Convert APIs into REST endpoints

Add unit test framework (e.g., unittest / pytest)

Final Notes

This project was designed to strictly follow the provided interfaces and constraints, while maintaining clarity, simplicity, and correctness.