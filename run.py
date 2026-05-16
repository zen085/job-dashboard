from dashboard.dashboard import main
from database.db import init_db

init_db()

if __name__ == "__main__":
    main()