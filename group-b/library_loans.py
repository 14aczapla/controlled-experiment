"""Library loan system. The required behaviour is described in SPECIFICATION.md."""
from dataclasses import dataclass, field
from datetime import date, timedelta

LOAN_LIMITS = {"student": 3, "staff": 5}
LOAN_DAYS = {"student": 14, "staff": 21}
FEE_PER_DAY = 0.25
FEE_CAP = 10.00
FEE_BLOCK_LIMIT = 5.00
MAX_RENEWALS = 1

@dataclass
class Book:
    book_id: str
    title: str
    reference: bool = False
    on_loan: bool = False

@dataclass
class Member:
    member_id: str
    kind: str
    fees: float = 0.0
    loans: list = field(default_factory=list)

@dataclass
class Loan:
    book: Book
    member: Member
    due: date
    renewals: int = 0

def loan_period(member):
    return timedelta(days=LOAN_DAYS[member.kind])

def is_overdue(loan, today):
    return today >= loan.due

class Library:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.loans = []

    def add_book(self, book):
        self.books[book.book_id] = book

    def add_member(self, member):
        if member.kind not in LOAN_LIMITS:
            raise ValueError("unknown member type")
        self.members[member.member_id] = member

    def borrow(self, member_id, book_id, today):
        member = self.members[member_id]
        book = self.books[book_id]
        if book.reference:
            raise ValueError("reference books cannot be borrowed")
        if book.on_loan:
            raise ValueError("book is already on loan")
        if len(member.loans) > LOAN_LIMITS[member.kind]:
            raise ValueError("loan limit reached")
        if member.fees > FEE_BLOCK_LIMIT:
            raise ValueError("unpaid fees too high")
        loan = Loan(book, member, today + loan_period(member))
        book.on_loan = True
        member.loans.append(loan)
        self.loans.append(loan)
        return loan

    def return_book(self, loan, today):
        late_days = (today - loan.due).days + 1
        fee = 0.0
        if late_days > 0:
            fee = min(late_days, FEE_CAP) * FEE_PER_DAY
        loan.member.fees += fee
        loan.member.loans.remove(loan)
        self.loans.remove(loan)
        return fee

    def renew(self, loan, today):
        if is_overdue(loan, today):
            raise ValueError("overdue loans cannot be renewed")
        if loan.renewals >= MAX_RENEWALS:
            raise ValueError("renewal limit reached")
        loan.due = today + loan_period(loan.member)
        return loan.due

    def pay(self, member_id, amount):
        member = self.members[member_id]
        if amount <= 0:
            raise ValueError("amount must be positive")
        member.fees -= amount
        if member.fees < 0:
            raise ValueError("amount is more than the member owes")

    def overdue_report(self, today):
        overdue = [loan for loan in self.loans if is_overdue(loan, today)]
        overdue.sort(key=lambda loan: loan.due, reverse=True)
        return [(loan.member.member_id, loan.book.book_id, loan.due) for loan in overdue]
