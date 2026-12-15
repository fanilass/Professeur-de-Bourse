"""Persistance locale SQLite de la progression et des transactions virtuelles."""
import sqlite3
from pathlib import Path
DB_PATH = Path(__file__).resolve().parents[1] / "data" / "professeur_bourse.db"

def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_PATH, check_same_thread=False)
    con.execute("CREATE TABLE IF NOT EXISTS progress (username TEXT, module TEXT, course TEXT, completed_at TEXT DEFAULT CURRENT_TIMESTAMP, PRIMARY KEY(username,module,course))")
    con.execute("CREATE TABLE IF NOT EXISTS trades (username TEXT, symbol TEXT, side TEXT, quantity INTEGER, price REAL, traded_at TEXT DEFAULT CURRENT_TIMESTAMP)")
    con.commit()
    return con

def completed(username):
    con=connect(); rows=con.execute("SELECT module,course FROM progress WHERE username=?",(username,)).fetchall(); con.close(); return set(rows)

def mark_complete(username,module,course):
    con=connect(); con.execute("INSERT OR IGNORE INTO progress(username,module,course) VALUES(?,?,?)",(username,module,course)); con.commit(); con.close()

def add_trade(username,symbol,side,quantity,price):
    con=connect(); con.execute("INSERT INTO trades(username,symbol,side,quantity,price) VALUES(?,?,?,?,?)",(username,symbol,side,quantity,price)); con.commit(); con.close()

def trades(username):
    con=connect(); rows=con.execute("SELECT symbol,side,quantity,price,traded_at FROM trades WHERE username=? ORDER BY traded_at DESC",(username,)).fetchall(); con.close(); return rows
