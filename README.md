# Lab Activity 4 - Design Patterns and Unit Testing

## Student Management System

This project demonstrates the use of the Singleton Design Pattern in a simple Python Student Management System.

## Design Pattern Used

The design pattern used in this project is the Singleton Design Pattern.

The Singleton Pattern ensures that only one instance of the StudentManager class exists during the execution of the program.

This pattern fits the Student Management System because the application only needs one central student manager to store and manage student records. Having one shared instance prevents different parts of the application from creating separate student lists.

## Features

The program can:

- Add students
- Display students
- Find students by ID
- Remove students
- Maintain a single StudentManager instance

## Project Structure

paz_justin_labactivity4/

    main.py
    student_manager.py
    test_student_manager.py
    README.md
    requirements.txt
    screenshots/

## How to Run

Make sure the virtual environment is activated.

Run the main program:

    python main.py

## How to Run Unit Tests

Run:

    python -m unittest test_student_manager.py -v

## Unit Test Cases

The project contains five meaningful test cases:

1. Test adding a student
2. Test finding an existing student
3. Test finding a nonexistent student
4. Test removing a student
5. Test that the Singleton Pattern returns the same instance

## Expected Test Result

All five tests should pass successfully.

    Ran 5 tests in ...s

    OK

## Conclusion

The project successfully demonstrates the Singleton Design Pattern and automated unit testing in Python. The StudentManager provides a single centralized instance for managing student records, while the unit tests verify that the application's main functions work correctly.