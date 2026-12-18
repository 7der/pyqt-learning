import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeView, QWidget, QVBoxLayout
from PyQt5.QtGui import QStandardItemModel, QStandardItem, QColor, QBrush

class TreeWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dictionary to QTreeView")
        self.resize(400, 300)
        


        # 1. Your dictionary of keys and lists
        data_dict = {"GET 4,7,8,9 MT": ["Ni Tank", "Sn Tank"],
        "GET 2,10,11,17 MT": ["Ni Tank", "Sn Tank"],
        "GET 12,19 MT": ["Ni Tank", "Sn Tank"],
        "GET 14,15,16,18 MT": ["Ni Tank", "Sn Tank"],
        "Dual Line 1": ["Ni Tank 1 Sulfanate", "Ni Tank 2 Sulfanate", "Ni Tank 3 Enhanced", "Sn Tank 4 Extol"],
        "Dual Line 2": ["Ni Tank 5 Sulfanate", "Ni Tank 6 Sulfanate", "Ni Tank 7 Enhanced", "Sn Tank 8 Extol"],
        "Dual Cu Line": ["Cu Tank", "Acid Tank", "Alkaline Tank"],
        "GET 2": ["Cu Tank"]}

        # 2. Create the Tree View widget
        self.tree_view = QTreeView()
        self.setCentralWidget(self.tree_view)

        # 3. Create the Model and set headers
        model = QStandardItemModel()
        model.setHorizontalHeaderLabels(["Machine Code / Tank Code"])
        
        # Define colors for rows
        parent_color = QColor("#404040") 
        child_color = QColor("#404040")
        ng_color = QColor("#F69697")
        good_color = "#88e788"
        font_color = QColor("#646464")
        
        for column in range(model.columnCount()):
            header_item = model.horizontalHeaderItem(column)
            if header_item:
                header_item.setBackground(QBrush(font_color))


        # 4. Use a nested for loop to populate the model from the dictionary
        # Get the invisible root item to serve as the top-level parent
        root_item = model.invisibleRootItem()

        for key, values in data_dict.items():
            # Create a top-level parent item for the key
            parent_item = QStandardItem(key)
            parent_item.setBackground(QBrush(parent_color))
            
            # Loop through the list of values and add them as children
            for val in values:
                if val == "Acid Tank" or  val == "Sn Tank 4 Extol":
                    child_item = QStandardItem(val)
                    child_item.setBackground(QBrush(ng_color))
                    parent_item.appendRow(child_item)
                else:
                    child_item = QStandardItem(val)
                    child_item.setBackground(QBrush(child_color))
                    parent_item.appendRow(child_item)

            
            # Append the parent branch to the root of the tree
            root_item.appendRow(parent_item)

        parent_item.setBackground(QBrush(parent_color))

        # 5. Bind the populated model to the tree view
        self.tree_view.setModel(model)
        
        # Optional: Auto-expand all sections on launch
        self.tree_view.expandAll()
        
        self.setStyleSheet("""
                    QWidget {background-color: #404040;
                    color: white;
                    }
                 
                    """)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TreeWindow()
    window.show()
    sys.exit(app.exec())
