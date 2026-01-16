
</head>
<body>

<h1>🚀 Team Project Planner</h1>
<p class="subtitle">
  Backend-only project planner built with Python, focusing on clean API design,
  file-based persistence, and strict constraint handling.
</p>

<span class="badge">Python</span>
<span class="badge">Backend</span>
<span class="badge">File-Based Persistence</span>
<span class="badge">Interview Project</span>

<hr>

<h2>📌 Overview</h2>
<div class="card">
  <p>
    This project implements a <strong>backend-only Team Project Planner</strong>.
    All interactions are performed through Python APIs that accept and return
    <strong>JSON strings</strong>, as defined in the provided base interfaces.
  </p>
  <p>
    There is <strong>no UI</strong> and <strong>no web server</strong>. The goal of
    this project is to demonstrate backend engineering fundamentals such as
    abstraction, validation, persistence, and correctness.
  </p>
</div>

<h2>✨ Features</h2>

<div class="card">
  <h3>👤 User Management</h3>
  <ul>
    <li>Create users with unique usernames</li>
    <li>List and describe users</li>
    <li>Update display names (username is immutable)</li>
    <li>Fetch teams a user belongs to</li>
  </ul>
</div>

<div class="card">
  <h3>👥 Team Management</h3>
  <ul>
    <li>Create teams with a valid admin</li>
    <li>Enforce unique team names</li>
    <li>Add / remove users (max 50 per request)</li>
    <li>Prevent admin removal</li>
    <li>List team members</li>
  </ul>
</div>

<div class="card">
  <h3>📋 Board & Task Management</h3>
  <ul>
    <li>Create boards per team</li>
    <li>Unique board names per team</li>
    <li>Add tasks only to OPEN boards</li>
    <li>Task lifecycle: OPEN → IN_PROGRESS → COMPLETE</li>
    <li>Close boards only when all tasks are COMPLETE</li>
    <li>Export board details to a readable text file</li>
  </ul>
</div>

<h2>🧱 Project Structure</h2>
<pre>
team_project_planner/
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
├── user_base.py
├── team_base.py
├── project_board_base.py
├── test_all_apis.py
├── requirements.txt
└── README.html
</pre>

<h2>🧠 Design Decisions</h2>
<div class="card">
  <h3>📦 File-Based Persistence</h3>
  <p>
    Data is stored using JSON files created lazily at runtime. This avoids manual
    setup and aligns perfectly with the assignment constraints.
  </p>

  <h3>🪶 No External Libraries</h3>
  <p>
    Only Python’s standard library is used. This avoids over-engineering and keeps
    the solution portable, simple, and easy to evaluate.
  </p>
</div>

<h2>⚠️ Error Handling</h2>
<div class="card">
  <p>Custom exceptions are used to represent failure scenarios clearly:</p>
  <ul>
    <li>InvalidInputException</li>
    <li>NotFoundException</li>
    <li>ConflictException</li>
    <li>PermissionException</li>
  </ul>
</div>

<h2>📌 Assumptions</h2>
<div class="card">
  <ul>
    <li>Team admin must always be a team member</li>
    <li>Team admin cannot be removed</li>
    <li>Task status transitions are linear</li>
    <li>Boards can only be closed when all tasks are COMPLETE</li>
    <li>Single-process execution (no concurrency handling)</li>
  </ul>
</div>

<h2>▶️ How to Run & Test</h2>
<div class="card">
  <p><strong>Requirements:</strong> Python 3.10+</p>
  <pre>python test_all_apis.py</pre>
  <p>
    This script tests all APIs, validates constraints, and generates runtime files
    automatically.
  </p>
</div>

<h2>🚀 Possible Improvements</h2>
<div class="card">
  <ul>
    <li>Replace JSON storage with a database</li>
    <li>Add authentication and authorization</li>
    <li>Handle concurrent access</li>
    <li>Expose APIs via REST</li>
    <li>Add formal unit tests</li>
  </ul>
</div>

<div class="footer">
  <hr>
  <p>
    ✅ This project was designed to strictly follow the provided interfaces and constraints, while maintaining clarity, simplicity, and correctness.
  </p>
</div>

</body>
</html>
