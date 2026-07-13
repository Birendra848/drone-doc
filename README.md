# drone-doc

A Python-based Linux workstation documentation tool that collects a comprehensive system snapshot and generates structured reports for troubleshooting, diagnostics, and environment documentation.

---

## Why drone-doc?

Diagnosing Linux workstation issues often begins with repeatedly asking for system information such as:

* CPU and memory
* Motherboard and BIOS
* GPU and drivers
* Storage devices
* PCIe and USB devices
* Network interfaces
* Display configuration
* Linux distribution and kernel
* Installed software
* ROS
* Gazebo
* CUDA
* OpenCV
* Docker
* Python
* and many other environment details.

Collecting this information manually is repetitive, time-consuming, and easy to do inconsistently.

**drone-doc** automates this process by collecting a snapshot of a Linux workstation and generating structured reports that can be shared with teammates, attached to bug reports, or uploaded to AI assistants such as ChatGPT for troubleshooting.

The project collects information only when it is executed. It is **not** a monitoring tool, does **not** run in the background, and does **not** continuously monitor system resources.

---

## Project Goals

The primary goals of this project are:

* Collect a reliable snapshot of a Linux workstation.
* Produce reports that are easy for both humans and AI tools to understand.
* Keep the codebase simple, readable, and maintainable.
* Minimize external dependencies.
* Document the project thoroughly as it evolves.

---

## Features

Current capabilities:

* Collect Linux system information using standard Linux commands
* Generate Markdown reports
* Generate JSON reports
* Continue collecting information if an individual command fails
* Record both successful and failed command execution

> **Note**
>
> This project is under active development. Features listed above represent the intended scope of the current milestone and may not all be implemented until the milestone is complete.

---

## Project Status

**Current Version:** Development (pre-v0.1.0)

The current milestone focuses on building a reliable foundation for collecting Linux system information and generating structured reports.

The project intentionally prioritizes correctness, readability, documentation, and maintainability over rapid feature development.

---

## Repository Structure

```text
drone-doc/
├── docs/          # Project documentation
├── modules/       # Python source modules
├── reports/       # Generated reports
├── tests/         # Project tests
├── main.py        # Application entry point
└── ...
```

| Directory  | Purpose                                |
| ---------- | -------------------------------------- |
| `docs/`    | Project architecture and documentation |
| `modules/` | System information collection modules  |
| `reports/` | Generated Markdown and JSON reports    |
| `tests/`   | Project tests                          |

---

## Requirements

* Linux
* Python 3.12 or newer

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd drone-doc
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Install project dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the application:

```bash
python main.py
```

---

## Output

The generated reports will be written to the `reports/` directory.

Planned output files:

```text
reports/
├── system_report.md
└── system_report.json
```

Both reports contain the same collected information in different formats.

---

## Design Principles

The project follows a small set of engineering principles.

### Keep It Simple

Avoid unnecessary abstractions and frameworks.

If a simpler solution is sufficient, prefer it.

### Readability First

Readable code is more valuable than clever code.

Future contributors should be able to understand the project without extensive explanation.

### One Responsibility per Module

Each Python module should have one clear purpose.

### Standard Library First

Prefer Python's standard library whenever practical.

Introduce external dependencies only when they provide clear value.

### Documentation is Part of Development

Documentation evolves alongside the code.

Every significant change should also update the relevant documentation.

---

## Roadmap

Planned future work includes:

* [ ] Expand Linux hardware information collection
* [ ] Improve report formatting
* [ ] Add additional Linux environment collectors
* [ ] Improve automated testing
* [ ] Package the project as an installable command-line application

---

## Contributing

Contributions are welcome.

Before proposing significant architectural changes, please open an issue to discuss the idea. The long-term goal of this project is to remain simple, maintainable, and easy to understand.

---

## License

This project is released under the MIT License.

See the `LICENSE` file for details.
