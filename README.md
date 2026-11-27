Library Management Information System (LMIS)
Project status: Planning and initial setup
Project Overview
The Library Management Information System is designed to improve the organization, accessibility, and management of library resources. Members can browse books, check out available copies, view borrowing history, and maintain personalized favorites lists. Library employees can manage catalog information, inventory, returns, and administrative reports.

This project is being developed for a Management Information Systems course. Its primary focus is business process improvement, information management, database design, and managerial decision-making. Python, Django, and MySQL will be used to implement the proposed solution.
Business Objectives
- Reduce manual recordkeeping and duplicate information.
- Centralize library data and improve inventory accuracy.
- Improve access to library resources and member experiences.
- Track borrowing, returns, and overdue loans.
- Provide management with useful information for purchasing and resource allocation decisions.
Stakeholders and Requirements
Library Members
- Register, log in, and log out.
- Browse, search, and filter the book catalog.
- View book details and availability.
- Check out available physical copies, subject to eligibility.
- View active loans, due dates, and borrowing history.
- Add and remove favorite books.
- Return physical books through the library's return process.
Library Employees / Administrators
- Add and update books, authors, and categories.
- Manage individual physical copies and their availability.
- Monitor active and overdue loans.
- Verify physical returns and update inventory.
- Access authorized administrative functions and reports.
Library Management
- Monitor inventory, membership, borrowing activity, and overdue loans.
- Identify popular books and categories.
- Use historical demand to support purchasing and resource allocation.
Non-Functional Requirements
- Usability: clear navigation and accessible, responsive interfaces.
- Security: authenticated accounts, hashed passwords, role-based authorization, and protected credentials.
- Reliability: consistent checkout and return transactions, with protection against double borrowing.
- Data integrity: primary keys, foreign keys, uniqueness constraints, and preserved transaction history.
- Maintainability: modular Django applications and documented setup.
- Privacy: restrict member borrowing records to authorized users.
- Performance: efficient catalog search and reporting for the intended library size.
Business Processes