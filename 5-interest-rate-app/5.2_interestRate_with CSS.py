from PyQt5.QtWidgets import QApplication, QWidget, QLabel,QPushButton ,QLineEdit, QVBoxLayout, QHBoxLayout , QFileDialog, QMessageBox, QTreeView, QMainWindow, QCheckBox
from PyQt5.QtGui import QStandardItemModel, QStandardItem
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
import os

class Finance_App(QMainWindow):
    def __init__(self):
        super(Finance_App,self).__init__()
        
        self.resize(800, 600)
        self.setWindowTitle("Finance App")
        
        self.main_window = QWidget()
        #
        self.rate_text =  QLabel("Interest Rate (%)")
        self.rate_input = QLineEdit()
        
        self.initial_text = QLabel("Initial Investment:")
        self.initial_input = QLineEdit()
        
        self.years_text = QLabel("Years to Invest:")
        self.years_input = QLineEdit()
        self.dark_mode = QCheckBox()
        self.dark_mode_text = QLabel("Dark Mode")

        
        # Create Tree View
        self.model = QStandardItemModel()
        self.model.setHorizontalHeaderLabels(["Year", "Total"])
        self.tree_view = QTreeView()
        self.tree_view.setModel(self.model)
        
        self.calc_button = QPushButton("Calculate")
        self.clear_button = QPushButton("Clear")
        self.save_button = QPushButton("Save")
        
        self.figure = plt.figure()
        self.canvas = FigureCanvas(self.figure)
        # like a giant canvas that holds a figure
        
        self.master_layout = QVBoxLayout()
        self.row1 = QHBoxLayout()
        self.row2 = QHBoxLayout()
        self.col1 = QVBoxLayout()
        self.col2 = QVBoxLayout()
        
        #
        self.row1.addWidget(self.rate_text)
        self.row1.addWidget(self.rate_input)
        self.row1.addWidget(self.initial_text)
        self.row1.addWidget(self.initial_input)
        self.row1.addWidget(self.years_text)
        self.row1.addWidget(self.years_input)
        self.row1.addWidget(self.dark_mode)
        self.row1.addWidget(self.dark_mode_text)
        #
        self.col1.addWidget(self.tree_view)
        self.col1.addWidget(self.calc_button)
        self.col1.addWidget(self.clear_button)
        self.col1.addWidget(self.save_button)
        
        self.col2.addWidget(self.canvas)
        
        self.row2.addLayout(self.col1,30)
        self.row2.addLayout(self.col2, 70)
        
        self.master_layout.addLayout(self.row1)
        self.master_layout.addLayout(self.row2)
        
        self.main_window.setLayout(self.master_layout)
        self.setCentralWidget(self.main_window)
        
        self.calc_button.clicked.connect(self.calc_interest)
        self.clear_button.clicked.connect(self.reset)
        self.save_button.clicked.connect(self.save_data)
        self.dark_mode.stateChanged.connect(self.toggle_mode)
        
        self.apply_styles()
        
    def apply_styles(self):
        self.setStyleSheet(
            """
             Finance_App{
                    background-color:#f0f0f0;
                    color:#000000
                }
                QLabel, QLineEdit, QPushButton{
                    background-color:#f8f8f8;
                    color:#000000;
                    
                }
                QTreeView{
                    background-color: #ffffff;
                    color:#000000;
                }
            
            """
        )
        
        if self.dark_mode.isChecked():
            self.setStyleSheet("""
                                Finance_App{
                                    background-color:#222222;
                                }
                                QLabel, QLineEdit, QPushButton{
                                    background-color:#333333;
                                    color:#eeeeee;
                                }
                                QTreeView{
                                    background-color: #444444;
                                    color:#eeeeee;
                                }
                                """)
            
        else:    
            pass
        
    def toggle_mode(self):
        self.apply_styles()
        
        
    def calc_interest(self):
        # errors = no data in input fields
        # error when calculating values/rates = error in computing
        # add item_year and item_total to TreeView as a list
        
        initial_investment = None
        self.model.clear()
        plt.style.use('seaborn-v0_8-pastel')
        
        try:
            interest_rate = float(self.rate_input.text())
    
            initial_investment = float(self.initial_input.text())
    
            num_years = int(self.years_input.text())
    
            
        except ValueError:
            QMessageBox.warning(self, "Error", "Invalid input, enter a number!")
            return
        
        total = initial_investment
        for year in range (1, num_years +1):
            total += total * (interest_rate/100)
            item_year = QStandardItem(str(year))
            item_total = QStandardItem("{:.2f}".format(total))
            self.model.appendRow([item_year, item_total])
            # mistake here before was passing 2 items instead of 1 list
            
        # Update plot
        self.figure.clear()
        ax = self.figure.subplots()
        years = list(range(1,num_years + 1))
        totals = [initial_investment*(1+interest_rate/100)** year for year in years]
        ax.plot(years, totals)  
        ax.set_title("Interest")
        ax.set_xlabel("Year")
        ax.set_ylabel("Total")
        self.model.setHorizontalHeaderLabels(["Year", "Total"])
        self.canvas.draw()
        
        
    def save_data(self):
        dir_path = QFileDialog.getExistingDirectory(self, "Select Directory")
        if dir_path:
            folder_path = os.path.join(dir_path, "Saved")
            os.makedirs(folder_path, exist_ok=True)
            
            file_path = os.path.join(folder_path, "results.csv")
            with open(file_path, "w") as file:
                    file.write("Year, Total\n")
                    for row in range(self.model.rowCount()):
                        year = self.model.index(row, 0).data()
                        total = self.model.index(row, 1).data()
                        file.write("{},{}\n".format(year, total))

            chart_path = os.path.join(folder_path, "chart.png")
            self.figure.savefig(chart_path)
            
            QMessageBox.information(self, "Save Results", "Results were saved to your folder:")
        else:
            QMessageBox.warning(self, "Save Results", "No directory selected")
                        
            
    def reset(self):
        self.rate_input.clear()
        self.initial_input.clear()
        self.years_input.clear()
        self.model.clear()
        self.figure.clear()
        self.model.setHorizontalHeaderLabels(["Year", "Total"])
        self.canvas.draw()
        
   
            
    
    # def saveImage(self):
    #     path = os.path.join(work_directory, self.save_folder)
    #     if not(os.path)

    
    # yearly = initial*(rate/100)
    
    # equation = yearly.text()
    # result = eval(equation)
    



if __name__ == "__main__":
    app = QApplication([])
    my_app = Finance_App()
    my_app.show()
    app.exec_()