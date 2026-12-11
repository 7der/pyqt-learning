#4.2 Styling with CSS

# Import Modules
import os
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QHeaderView, QComboBox, QTableWidget, QTableWidgetItem, QDateEdit,QPushButton ,QLineEdit, QVBoxLayout, QHBoxLayout , QComboBox , QListWidget, QFileDialog, QMessageBox # type: ignore
from PyQt5 .QtCore import Qt, QDate # type: ignore
from PyQt5.QtGui import QPixmap
from PIL import Image, ImageFilter, ImageEnhance
from pathlib import Path
from PyQt5.QtSql import QSqlDatabase, QSqlQuery

import sys
#App Settings
# app = QApplication([])
# main_window = QWidget()

# Create Database
database = QSqlDatabase.addDatabase("QSQLITE")
database.setDatabaseName("expense.db")
if not database.open():
    QMessageBox.critical(None, "Error", "Could not open your Database")
    sys.exit(1) # 1sec

# Table Definition/schema
query = QSqlQuery()
query.exec("""
        CREATE TABLE IF NOT EXISTS expense (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        category TEXT,
        amount REAL,
        description TEXT
        )        
        """)



class Expense_Tracker(QWidget):
    def __init__(self):
        super().__init__()
        
        # Main App Objects  & settings
        self.setFixedSize(550, 500)
        self.setWindowTitle("Expense Tracker")

        text_date = QLabel("Date: ")
        text_category = QLabel("Category: ")
        text_amount = QLabel("Amount: ")
        text_description = QLabel("Description: ")
        self.amount_box = QLineEdit() 
        self.description_box = QLineEdit()
        self.category_box = QComboBox()
        self.date_box = QDateEdit()
        self.date_box.setDate(QDate.currentDate())
    
        self.add_expense_button = QPushButton("Add Expense")
        self.del_expense_button = QPushButton("Delete Expense")
        self.table = QTableWidget()
        
        horizontal_header = [
            "ID", "Date", "Category", "Amount", "Description"
            ]
        # vertical_header = [
        #     "1", "2", "3", "4"
        # ]

        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(horizontal_header)
        # self.table.setRowCount(4)
        # self.table.setVerticalHeaderLabels(vertical_header)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.sortByColumn(1, Qt.DescendingOrder)
        # Design App with Layouts
        
        self.category_box.addItems(["Food", "Transportation", "Rent", "Shopping", "Entertainment", "Bills"])
        
        self.setStyleSheet("""
                           QWidget {background-color: #B8C9E1}
                           
                           QLabel{
                               color: #FFFFE0 ;
                               font-size: 14px;
                           }
                           
                           QLineEdit, QComboBox, QDateEdit{
                               background-color: #B8C9E1;
                               color: #333;
                               border: 1px solid #444;
                               padding: 5px;
                           }
                           
                           QTableWidget{
                               background-color: #B8C9E1;
                               color: #333;
                               border: 1px solid #444;
                               selection-background-color: #ddd;
                           }
                           QHeaderView{
                                background-color: #FFFFFF;
                                color: #333;
                                selection-background-color: #ddd;
                           }
                           QPushButton{
                               background-color: #4CAF50;
                               color: #FFF;
                               border: none;
                               padding: 8px 16px;
                               font-size: 14px;
                           }
                            
                           QPushButton:hover{background-color: #45a049}
                           
                           """)
        
        self.master_layout = QVBoxLayout()
        self.row1 = QHBoxLayout()
        self.row2 = QHBoxLayout()
        self.row3 = QHBoxLayout()
        self.row4 = QHBoxLayout()
        
        self.row1.addWidget(text_date)
        self.row1.addWidget(self.date_box)
        self.row1.addWidget(text_category)
        self.row1.addWidget(self.category_box)

        self.row2.addWidget(text_amount)
        self.row2.addWidget(self.amount_box)
        self.row2.addWidget(text_description)
        self.row2.addWidget(self.description_box)

        self.row3.addWidget(self.add_expense_button)
        self.row3.addWidget(self.del_expense_button)

        self.master_layout.addLayout(self.row1)
        self.master_layout.addLayout(self.row2)
        self.master_layout.addLayout(self.row3)
        self.master_layout.addWidget(self.table)
        self.setLayout(self.master_layout)
        
        self.load_table()
        self.add_expense_button.clicked.connect(self.add_expense)
        self.del_expense_button.clicked.connect(self.del_expense)
    
    # Db to table in UI
    def load_table(self):
        self.table.setRowCount(0)
        
        query = QSqlQuery("SELECT * FROM expense")
        query.exec()
        row = 0 
        while query.next(): #loops on all rows
            expense_id = query.value(0)
            expense_date = query.value(1)
            expense_category = query.value(2)
            expense_amount = query.value(3)
            expense_description = query.value(4)
            
            # Add values to Table
            self.table.insertRow(row)
            
            self.table.setItem(row, 0, QTableWidgetItem(str(expense_id)))
            self.table.setItem(row, 1, QTableWidgetItem(expense_date))
            self.table.setItem(row, 2, QTableWidgetItem(expense_category))
            self.table.setItem(row, 3, QTableWidgetItem(str(expense_amount)))
            self.table.setItem(row, 4, QTableWidgetItem(expense_description))
            
            row += 1
            
    
    def add_expense(self):
        # get values from widgets
        # get db size/last row/first row
        date = self.date_box.date().toString("yyyy-MM-dd")
        category = self.category_box.currentText()
        amount = self.amount_box.text()
        description = self.description_box.text()
        
        query = QSqlQuery()
        query.prepare("""
                      INSERT INTO expense(date, category, amount, description)
                      VALUES(?, ?, ?, ?)
                      """)
        query.addBindValue(date)
        query.addBindValue(category)
        query.addBindValue(amount)
        query.addBindValue(description)
        query.exec()
        
        self.date_box.setDate(QDate.currentDate())
        self.description_box.clear()
        self.amount_box.clear()
        self.category_box.setCurrentIndex(0)
        
        self.load_table()

    def del_expense(self):
        selected_row = self.table.currentRow()
        if selected_row == -1:
            QMessageBox.warning(self, "No Expense Chosen", "Please choose an expense to delete.")
            return
        
        expense_id = int(self.table.item(selected_row,0).text())
        
        confirm = QMessageBox.question(self, "Are you sure?", "Delete Expense?", QMessageBox.Yes | QMessageBox.No)
        
        if confirm == QMessageBox.No:
            return
        
        query = QSqlQuery()
        query.prepare("DELETE FROM expense WHERE ID = ?")
        query.addBindValue(expense_id)
        query.exec()
        
        self.load_table()
    

# main = Expense_Tracker()


if __name__ == "__main__":
    app = QApplication([])
    main = Expense_Tracker()
    main.show()
    app.exec_()