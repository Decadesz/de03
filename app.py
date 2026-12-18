import os
import sqlite3
from contextlib import closing
from html import escape
from wsgiref.simple_server import make_server

MYSQL = bool(os.getenv("DB_HOST"))
ENGINE = "MySQL" if MYSQL else "SQLite"
TITLE = "Nguyễn Trí Nhân · DH52301362-Xin Chào Ca2"


def connect():
    if MYSQL:
        import pymysql
        return pymysql.connect(host=os.environ["DB_HOST"], user=os.environ["DB_USER"],
                               password=os.environ["DB_PASSWORD"],
                               database=os.environ["DB_NAME"], charset="utf8mb4")
    return sqlite3.connect(os.getenv("SQLITE_FILE", "local.db"))


def init_db():
    with closing(connect()) as db:
        c = db.cursor()
        c.execute("CREATE TABLE IF NOT EXISTS `user` "
                  "(id INTEGER PRIMARY KEY, name VARCHAR(100) NOT NULL)")
        c.execute("SELECT 1 FROM `user` LIMIT 1")
        if not c.fetchone():
            values = "%s,%s" if MYSQL else "?,?"
            c.executemany("INSERT INTO `user` (id,name) VALUES (" + values + ")",
                          [(1, "Nguyễn Trí Nhân"), (2, "An"), (3, "Bình")])
        db.commit()


def home(environ, start_response):
    with closing(connect()) as db:
        c = db.cursor()
        c.execute("SELECT id, name FROM `user` ORDER BY id")
        users = c.fetchall()
    rows = "".join(f"<tr><td>{uid}</td><td>{escape(name)}</td></tr>" for uid, name in users)
    heading = f"Danh sách người dùng ({len(users)})"
    page = f"""<!doctype html><html lang="vi"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Đề 04 · Người dùng</title>
    <style>body{{margin:8vh auto;max-width:690px;padding:20px;background:#edf4f6;
    color:#12364b;font:17px system-ui}}small{{color:#007364;font-weight:700}}
    table{{border-collapse:collapse;background:white;width:100%}}
    td,th{{padding:14px;text-align:left;border-bottom:1px solid #dbe6ea}}
    th{{background:#12364b;color:white}}</style>
    <small>OSS / ĐỀ 04　·　{ENGINE}</small><h1>{escape(TITLE)}</h1>
    <h2>{heading}</h2><table><thead><tr><th>id</th><th>name</th></tr></thead>
    <tbody>{rows}</tbody></table></html>"""
    start_response("200 OK", [("Content-Type","text/html; charset=utf-8")])
    return [page.encode("utf-8")]


if __name__ == "__main__":
    init_db()
    with make_server("0.0.0.0", int(os.getenv("PORT", "8000")), home) as httpd:
        httpd.serve_forever()
