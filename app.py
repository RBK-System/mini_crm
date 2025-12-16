from database.db import create_tables
from ui.main_window import MainWindow


def main():
    create_tables()
    app = MainWindow()
    app.mainloop()


if __name__ == "__main__":
    main()
