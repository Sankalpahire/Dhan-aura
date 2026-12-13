from services.finance import Finance
from reports.finance_reports import Financereports
from ui.menus import main_menu


if __name__ == "__main__":
    Fin = Finance()
    Report = Financereports()

    main_menu(Fin, Report)
