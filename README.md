\# Secure Coding Review



\##  Project Overview

This project demonstrates \*\*Secure Coding Practices\*\* by comparing a \*\*vulnerable login system\*\* with a \*\*secure login system\*\* using Python and SQLite.  

The goal is to highlight the risks of \*\*SQL Injection\*\* and show how to mitigate them using \*\*parameterized queries\*\* and \*\*bcrypt password hashing\*\*.



---



\##  Project Structure

CodeAlpha\_SecureLogin/

│

├── vulnerable/

│ ├── create\_db\_plain.py # Creates insecure database with plain text passwords

│ ├── login\_vulnerable.py # Vulnerable login system (prone to SQL Injection)

│ └── users.db # Insecure database

│

├── secure/

│ ├── create\_db\_secure.py # Creates secure database with hashed passwords

│ ├── login\_secure.py # Secure login system (prevents SQL Injection)

│ └── secure\_users.db # Secure database

│

└── SecureCodingReview.md # Documentation of vulnerabilities \& fixes



yaml

Copy code



---



\##  Vulnerable Login (for demonstration only)

The vulnerable system executes SQL queries directly using string concatenation.  

Example of SQL Injection:

```bash

python login\_vulnerable.py "' OR '1'='1' -- " anything

Output:



java

Copy code

Login successful (vulnerable)

This shows how attackers can bypass authentication.



&nbsp;Secure Login

The secure system uses:



Parameterized SQL queries (prevent SQL Injection)



bcrypt password hashing (protects passwords at rest)



Example usage:



bash

Copy code

\# Correct credentials

python login\_secure.py admin 12345

\# Output: Login successful (secure)



\# Wrong password

python login\_secure.py admin wrong

\# Output: Invalid credentials



\# SQL injection attempt

python login\_secure.py "' OR '1'='1" anything

\# Output: Invalid credentials



&nbsp;How to Run

Clone this repository:



bash

Copy code

git clone https://github.com/Ayush-7649/CodeAlpha\_SecureLogin.git

cd CodeAlpha\_SecureLogin

Install dependencies:



bash

Copy code

pip install bcrypt

Run the vulnerable version:



bash

Copy code

cd vulnerable

python create\_db\_plain.py

python login\_vulnerable.py admin 12345

Run the secure version:



bash

Copy code

cd ../secure

python create\_db\_secure.py

python login\_secure.py admin 12345

📝 Findings \& Best Practices

&nbsp;Vulnerable: String concatenation in SQL queries → leads to SQL Injection.



&nbsp;Vulnerable: Plaintext password storage.



&nbsp;Secure: Parameterized queries (? placeholders in SQLite).



&nbsp;Secure: Passwords hashed with bcrypt.



👨‍💻 Author

Ayush Sahu

Intern at CodeAlpha

