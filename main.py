import sqlite3

DB_PATH = "todo.db"

def get_connection():
  return sqlite3.connect(DB_PATH)

def init_db():
  conn = get_connection()
  cur = conn.cursor()
  cur.execute(
    """
    create table if not exists todo (
      id integer primary key autoincrement,
      title text not null,
      done integer not null default 0
    )
    """
  )
  conn.commit()
  conn.close()

def add_todo(title: str):
  conn = get_connection()
  cur = conn.cursor()
  cur.execute(
    "insert into todo (title, done) values (?, ?)",
    (title, 0),
  )
  conn.commit()
  conn.close()

if __name__ == "__main__":
  init_db()
  add_todo("파이썬 DB 실습하기")


if __name__ == "__main__":
  init_db()
