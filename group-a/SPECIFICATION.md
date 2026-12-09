# Specification: Library loan system

The program `library_loans.py` manages book loans for a small university library.
Review the program against the rules below. Each rule has a number (R1, R2, ...).

## Books and members

- **R1.** Every book has an ID, a title and a flag that says whether it is a reference book.
- **R2.** There are two member types: `student` and `staff`. Adding a member of any other type is an error.

## Borrowing

- **R3.** A member can borrow a book only if all of these are true:
  - the book is not a reference book (reference books cannot be borrowed);
  - the book is not already on loan;
  - the member has fewer loans than their limit: a student can have at most **3** books on loan at the same time, a staff member at most **5**;
  - the member's unpaid fees are **less than 5.00**. A member who owes 5.00 or more cannot borrow.
- **R4.** If any condition in R3 is false, borrowing raises an error and nothing changes.
- **R5.** The loan period is **14 days** for students and **28 days** for staff. The due date is the borrow date plus the loan period.
- **R6.** After a successful loan, the book is marked as on loan.

## Returning

- **R7.** A book returned on or before its due date is not late and has no fee.
- **R8.** A book returned after its due date is late. The number of late days is the number of days between the due date and the return date. Example: due on 10 March, returned on 12 March, gives 2 late days.
- **R9.** The late fee is **0.25 per late day**. The fee for one loan is never more than **10.00**.
- **R10.** The late fee is added to the member's unpaid fees.
- **R11.** After a return, the loan is closed and the book is available to borrow again.

## Renewing

- **R12.** A loan can be renewed **at most once**.
- **R13.** A loan that is already overdue (today is after the due date) cannot be renewed. A loan can be renewed on its due date.
- **R14.** Renewal moves the due date forward by one loan period (R5), counted from the **current due date**, not from the renewal date.

## Paying fees

- **R15.** A member can pay part or all of their unpaid fees. The amount must be more than 0 and must not be more than what the member owes. Otherwise, the payment raises an error and nothing changes.

## Overdue report

- **R16.** The overdue report lists all open loans whose due date is before the report date.
- **R17.** The report is sorted by due date, **oldest due date first**. Each entry shows the member ID, the book title and the due date.
