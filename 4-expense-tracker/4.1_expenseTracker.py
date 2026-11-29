# Import Modules
import os
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QComboBox, QTableWidget, QDateEdit, QPushButton ,QLineEdit, QVBoxLayout, QHBoxLayout , QComboBox , QListWidget, QFileDialog # type: ignore
from PyQt5 .QtCore import Qt # type: ignore
from PyQt5.QtGui import QPixmap
from PIL import Image, ImageFilter, ImageEnhance
from pathlib import Path
from PyQt5.QtSql import QSqlDatabase, QSqlQuery

#App Settings
# app = QApplication([])
# main_window = QWidget()




class Expense_Tracker(QWidget):
    def __init__(self):
        super().__init__()
        
        # Main App Objects  & settings
        self.setFixedSize(550, 500)
        self.setWindowTitle("Expense Tracker 2.0")

        text_date = QLabel("Date: ")
        text_category = QLabel("Category: ")
        text_amount = QLabel("Amount: ")
        text_description = QLabel("Description: ")
        self.amount_textbox = QLineEdit() 
        self.description = QLineEdit()
        self.category = QComboBox()
        self.date = QDateEdit()
    
        self.add_expense = QPushButton("Add Expense")
        self.del_expense = QPushButton("Delete Expense")
        self.table = QTableWidget()
        
        horizontal_header = [
            "ID", "Date", "Category", "Amount", "Description"
            ]
        vertical_header = [
            "1", "2", "3", "4"
        ]

        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(horizontal_header)
        # self.table.setRowCount(4)
        # self.table.setVerticalHeaderLabels(vertical_header)

        self.master_layout = QVBoxLayout()
        
        self.row1 = QHBoxLayout()
        self.row2 = QHBoxLayout()
        self.row3 = QHBoxLayout()
        self.row4 = QHBoxLayout()
        
        self.row1.addWidget(text_date)
        self.row1.addWidget(self.date)
        self.row1.addWidget(text_category)
        self.row1.addWidget(self.category)

        self.row2.addWidget(text_amount)
        self.row2.addWidget(self.amount_textbox)
        self.row2.addWidget(text_description)
        self.row2.addWidget(self.description)

        self.row3.addWidget(self.add_expense)
        self.row3.addWidget(self.del_expense)

        self.master_layout.addLayout(self.row1)
        self.master_layout.addLayout(self.row2)
        self.master_layout.addLayout(self.row3)
        self.master_layout.addWidget(self.table)
        self.setLayout(self.master_layout)

        self.query = QSqlQuery()
        # Create a table
        self.query.exec_("""
        CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT
        date TEXT,
        category TEXT,
        amount REAL,
        description TEXT
          )        
        """)


    
    #self.query.exec_(""""
    # SELECT * FROM expenses
    # 
    # """")

    def load_expense_table(self):
        while query.next():
            expense_id = query.value(0)
            date = query.value(1)
            category = query.value(2)
            amount = query.value(3)
            description = query.value(4)

            self.expense_table.insertRow(row)
            self.expense_table.setItem(row, 0, QTableWidgetItem(str(expense_id)))
            self.expense_table.setItem(row, 1, QTableWidgetItem(date))
            self.expense_table.setItem(row, 2, QTableWidgetItem(category))
            self.expense_table.setItem(row, 3, QTableWidgetItem(str(amount)))
            self.expense_table.setItem(row, 4, QTableWidgetItem(description))

    
# checks all values of database and displays it


# main = Expense_Tracker()


if __name__ == "__main__":
    app = QApplication([])
    main = Expense_Tracker()
    main.show()
    app.exec_()