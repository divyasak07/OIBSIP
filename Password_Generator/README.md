Random Password Generator 🔐

📌 Project Overview

The Random Password Generator is a Python-based application designed to generate strong, secure, and random passwords based on user-defined preferences.

Users can customize their passwords by selecting the desired length and character types, including uppercase letters, lowercase letters, numbers, and special symbols.

The project demonstrates Python programming concepts such as user input, conditional statements, loops, string manipulation, and random password generation.

🎯 Objectives

- Generate strong and random passwords.
- Allow users to customize password length.
- Provide options to include different character types.
- Ensure generated passwords meet the selected criteria.
- Validate user inputs.
- Improve password security through random generation.

🛠️ Technologies Used

- Programming Language: Python
- Modules: random, string
- Concepts: Variables, Loops, Conditional Statements, Functions, User Input, Exception Handling.

✨ Features

- Custom password length (minimum 8 characters).
- Uppercase letter support (A–Z).
- Lowercase letter support (a–z).
- Number support (0–9).
- Special character support (!, @, #, $, etc.).
- User-defined character selection.
- Input validation for password length.
- Ensures at least two character types are selected.
- Generates passwords based on user preferences.
- Option to generate multiple passwords without restarting the program.

🔐 Password Generation Logic

The application uses Python's "random" and "string" modules to generate passwords.

The password is created by combining the character types selected by the user.

Supported Character Types:

Character Type| Examples
Uppercase| ABCDEFG
Lowercase| abcdefg
Numbers| 123456789
Symbols| @#$%&*!

▶️ How to Run the Project

Step 1: Install Python on your computer.

Step 2: Clone the GitHub repository.

git clone YOUR_GITHUB_REPOSITORY_LINK

Step 3: Open the project folder.

cd Random-Password-Generator

Step 4: Run the Python program.

python password_generator.py

Step 5: Enter your preferred password length and select the character types.

💻 Sample Output

===== RANDOM PASSWORD GENERATOR =====

Enter password length (minimum 8): 12

Select character types:
1. Uppercase letters
2. Lowercase letters
3. Numbers
4. Special symbols

Enter your choices (e.g. 1 2 3 4): 1 2 3 4

Generated Password: G7@kP9#mL2$x

Do you want to generate another password? (yes/no): yes

Generated Password: R8&vT5!qN3@z

Thank you for using Password Generator!

📚 Learning Outcomes

Through this project, I learned:

- How to use Python's built-in modules.
- How to generate random passwords.
- How to work with strings and character sets.
- How to use loops and conditional statements.
- How to implement input validation.
- How to create reusable functions.
- How to build an interactive command-line application.

🚀 Future Improvements

- Develop a graphical user interface using Tkinter.
- Use Python's "secrets" module for cryptographically secure passwords.
- Add password strength indicators.
- Integrate clipboard functionality.
- Add an option to exclude ambiguous characters.
- Maintain the last five generated passwords during the session.
- Add customizable password complexity controls.

🔒 Security Note

The beginner version uses Python's "random" module for educational purposes. It is not recommended for generating passwords intended to protect important accounts.

The advanced version will use Python's "secrets" module for cryptographically secure password generation.

Generated passwords should not be stored in plain-text files or shared with others.

👩‍💻 Author

Divya Sakre

B.Tech – Artificial Intelligence & Machine Learning

Aspiring Software & Technology Professional

---

⭐ This project is part of my Python development learning journey. Feedback and suggestions are welcome!