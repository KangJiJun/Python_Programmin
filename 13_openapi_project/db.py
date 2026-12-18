import os
import sqlite3
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "performance.db")

class DB:
    def __init__(self,db_path):
        self.conn = sqlite3.connect(db_path,check_same_thread=False)
        self.cur = self.conn.cursor()
        self.cur.execute("""
                    CREATE TABLE IF NOT EXISTS performance (
                        day INTEGER PRIMARY KEY,
                        solve_cnt INTEGER NOT NULL,
                        avg_level REAL
                    );
                """)
        self.conn.commit()
    def __insert_value__(self,day,solve_cnt,avg_level):
        self.cur.execute("""
                         INSERT OR IGNORE INTO performance
                         (day,solve_cnt,avg_level)
                         VALUES (?,?,?);
                         """,(day,solve_cnt,avg_level,))
        self.conn.commit()
    def plot_performance(self,day1,day2):
        df = pd.read_sql_query("""
                        SELECT * FROM performance
                        WHERE day BETWEEN ? AND ?;
                        """,
            self.conn,params=(day1,day2)
        )
        return df
    def update_history(self,day,solve_cnt,avg_level):
        self.__insert_value__(day,0,0.0)
        self.cur.execute(
            "SELECT * FROM performance WHERE day = ?;",
            (day,)
        )
        data = self.cur.fetchone()
        nw_data = (solve_cnt+data[1],(solve_cnt*avg_level+data[1]*data[2])/(solve_cnt+data[1]),day)
        self.cur.execute(
            """
                UPDATE performance
                SET solve_cnt = ?, avg_level = ?
                WHERE day = ?;
            """,nw_data
        )
        self.conn.commit()