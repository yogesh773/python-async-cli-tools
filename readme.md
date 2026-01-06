
# Python Backend & Automation Practice

This repository contains my Python practice work focused on **automation and backend development**, following guidance to avoid data science and focus on practical engineering use cases.

The work here reflects backend thinking, scripting, and automation tasks commonly used in DevOps and backend roles.

---

## Topics Covered

### 1. Core Python & Standard Library
- Data types: list, tuple, set, dictionary
- Control flow: if/else, for, while, break, continue
- Functions and recursion
- String operations
- Basic arithmetic and logical operations

---

### 2. File Handling & Automation
- Reading and writing files
- Append and overwrite modes
- Processing file content
- Practical automation-style scripts
- Parsing numbers and performing validations

---

### 3. Working with JSON
- Parsing JSON using `json.loads()` and `json.load()`
- Writing JSON using `json.dumps()` and `json.dump()`
- Modifying JSON structures
- File-based JSON handling

Example use cases:
- Config files
- API-style data structures
- Backend data processing

---

### 4. Async Programming (asyncio)
- `async` / `await`
- Concurrent execution
- `asyncio.sleep`
- Futures
- Locks for shared resources
- `create_task`, `gather`
- `TaskGroup`

These examples demonstrate **non-blocking backend execution** and concurrency.

---

### 5. CLI Utilities
- Command-line tools using `argparse`
- File downloader using `requests`
- Streaming downloads
- Handling CLI arguments (`-o`, `--output`)

Example:
```bash
python cli-utilities.py <url> -o output_file
````

---

### 6. Backend-Oriented Examples

* Backend-style Python programs
* Async task handling
* JSON-based data processing
* FastAPI basics for lightweight backend services

---

### 7. Automation & DevOps Mindset

* Script-based automation
* File and data processing
* Backend service readiness
* Foundation for CI/CD integration

---

## Project Structure

```
.
├── cli-utilities.py
├── async_examples.py
├── json_demo.py
├── file_handling.py
├── fastapi_examples/
├── automation_scripts/
├── data.json
├── README.md
```

---

## Learning Objective

* Strengthen backend thinking using Python
* Practice automation scripting
* Prepare for DevOps and CI/CD workflows
* Build real-world backend utilities

---

## Next Steps

* Add unit testing using `pytest`
* Expand FastAPI services
* Integrate scripts with CI/CD pipelines
* Dockerize selected utilities

---

**Author:** Yogesh Yadav
