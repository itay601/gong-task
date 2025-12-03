# Gong In-Office Coding Evaluation - Java

Welcome to the Java starter project for Gong's coding evaluation!

## Getting Started

### Prerequisites

You will need the following installed on your machine:
- Java 8 or higher
- [Maven](https://maven.apache.org/) for build and dependency management

### Setup

1. Install dependencies and build the project:
```bash
mvn clean install
```

This will download all required dependencies and compile the project.

### Running the Application

To execute the app, you can run:
```bash
mvn compile exec:java
```

### Running Tests

To run the tests:
```bash
mvn test
```

### Opening in IntelliJ IDEA

1. Open IntelliJ IDEA
2. Select **File → New → Project from Existing Sources...**
3. Navigate to the `java-project` directory
4. Select the `pom.xml` file
5. Click **Open**
6. IntelliJ will automatically import the Maven project and download dependencies
7. Wait for indexing to complete

Once imported, you can:
- Run the application by right-clicking on `App.java` and selecting **Run 'App.main()'**
- Run tests by right-clicking on `AppTest.java` and selecting **Run 'AppTest'**
- Use Maven commands from the Maven tool window (View → Tool Windows → Maven)

## Project Structure

```
java-project/
├── src/
│   ├── main/
│   │   ├── java/io/gong/
│   │   │   └── App.java           # Application entry point
│   │   └── resources/io/gong/
│   │       └── calendar.csv       # Example calendar data
│   └── test/
│       └── java/io/gong/
│           └── AppTest.java       # Unit tests
├── pom.xml                        # Maven configuration
└── README.md                      # This file
```

## Your Task

Implement a calendar application that can find available time slots. See the main [README.md](../README.md) in the root directory for complete requirements.

### Method Signature

```java
import java.time.Duration;
import java.time.LocalTime;
import java.util.List;

// Returns a list of time ranges (start, end) representing continuous periods when a meeting can start.
// Note: You may choose to create a custom class instead of using a Pair/Tuple if you prefer.
List<Pair<LocalTime, LocalTime>> findAvailableSlots(List<String> personList, Duration eventDuration);
```

## Tips

- The calendar data is available in `src/main/resources/io/gong/calendar.csv`
- Java 8's `java.time` package provides useful classes like `LocalTime`, `Duration`, etc.
- Consider using classes to represent Calendar, Event, Person, etc.
- Follow object-oriented design principles (SOLID)
- Write clean, modular, and well-documented code
- Don't forget to implement 2-3 meaningful tests using JUnit!

Good luck!
