from gui.interface import start_application
from database.history import create_history_table

create_history_table()
start_application()