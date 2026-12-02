 Secure Coding Review: Vulnerable Login System

 Project Overview
This project demonstrates a secure coding review of a Python-based login system. The objective was to identify security vulnerabilities, exploit them to prove their risk, and implement remediation steps to fix the flaws.

 Findings Summary
I reviewed the `vulnerable_app.py` script and identified four critical security vulnerabilities:

1. *SQL Injection (SQLi) - Critical Risk*
   - *Location:* `vulnerable_app.py`, line 25.
   - *Description:* The code uses string formatting (`f-strings`) to build SQL queries. This allows an attacker to inject malicious SQL commands.
   - *Proof of Concept:* By entering `admin' --` as the username, the password check is bypassed, and the attacker logs in as the administrator without a password.

2. *Plaintext Password Storage - Critical Risk*
   - *Location:* `vulnerable_app.py`, line 14.
   - *Description:* Passwords are stored in the database in plain text (e.g., `password123`). If the database is compromised, attackers immediately have access to all user accounts.

3. *Hardcoded Secrets - High Risk*
   - *Location:* `vulnerable_app.py`, line 4.
   - *Description:* The API key is hardcoded directly in the source code. If the code repository is leaked or made public, the secret is exposed.

4. *Information Leakage - Medium Risk*
   - *Location:* `vulnerable_app.py`, line 27 & 34.
   - *Description:* The application prints the raw SQL query and the API key to the console, which could expose sensitive information in a production environment.

 Remediation Steps
To fix these vulnerabilities, I created a secure version of the application (`secure_app.py`) implementing the following best practices:

1. *Parameterized Queries:* Replaced f-strings with `?` placeholders to ensure the database treats user input strictly as data, not executable code. This completely prevents SQL Injection.
2. *Password Hashing & Salting:* Utilized `hashlib.pbkdf2_hmac` with a random salt to hash passwords before storing them. This ensures that even if the database is stolen, the passwords cannot be easily read.
3. *Environment Variables:* Moved the hardcoded API key to an environment variable so it is never exposed in the source code.
4. *Remove Debugging:* Removed all `print` statements that exposed raw SQL queries and API keys.

  Conclusion
This review highlights the importance of secure coding principles. By implementing parameterized queries and proper cryptographic hashing, we can completely eliminate SQL Injection attacks and protect user data.