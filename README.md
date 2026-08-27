# Weather Forecast & Travel Packing Assistant
#### Video Demo: [https://www.youtube.com/watch?v=e_shNUmQa4M](https://www.youtube.com/watch?v=e_shNUmQa4M)

#### Description:
The **Weather Forecast & Travel Packing Assistant** is a command-line Python application developed as the final project for CS50P. The primary objective of this software is to solve a common, everyday problem: the anxiety and guesswork of packing for a trip. When traveling, weather conditions can change drastically depending on the destination, often leading travelers to forget essential items or pack inappropriate clothing. This program streamlines the entire process by combining live meteorological data retrieval with local rule-based configuration management.

When executed, the program prompts the user to enter their travel destination. It then securely connects to the OpenWeatherMap API to pull real-time temperature data. Following this, the application evaluates the temperature against customizable thresholds stored locally and generates a clean, professional, tabular packing list directly in the terminal, complete with weather-specific gear and universal travel essentials.

### Project Files & ArchitectureK

The project directory consists of the following core files, each serving a distinct architectural purpose:

* **`project.py`**: This is the main execution script containing the core application logic. It houses the `main()` function alongside four modular custom functions (`fetch_weather`, `load_rules`, `get_temperature_category`, and `print_packing_list`). Decoupling the logic into separate functions ensures clean execution flow and makes individual components testable.
* **`test_project.py`**: This file contains the automated test suite built for `pytest`. It features test functions matching the custom functions in `project.py` (`test_get_temperature_category`, `test_load_rules`, and `test_fetch_weather`). To ensure tests run reliably offline without external network dependencies, it utilizes Python's `unittest.mock` and `@patch` decorators to simulate API responses and file reading behaviors.
* **`rules.json`**: Serving as the local data store or configuration file, this JSON document holds structured dictionaries for temperature-based rules (cold, moderate, and hot ranges), condition rules, and universal travel essentials. Using a JSON file instead of hardcoding lists directly into Python allows users to update packing rules dynamically without modifying the source code.
* **`requirements.txt`**: This configuration file lists all external, third-party Python packages required to run the project (`requests` and `pytest`), enabling seamless installation via `pip install -r requirements.txt`.

### Design Choices & Trade-offs

During the development of this project, several architectural decisions were made:
1. **Modular Functions vs. Monolithic Main:** Initially, all code was written inside a single `main()` function. However, to comply with CS50P testing requirements and adhere to best practices in software engineering, the code was refactored into distinct functional blocks. This separation of concerns allows `pytest` to target isolated logic units cleanly.
2. **JSON Configuration:** Hardcoding clothing items inside conditional Python statements would make the program rigid. Implementing an external `rules.json` file decouples data from logic, making the application easily scalable if a user wants to add new clothing categories or travel gear.

