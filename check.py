import os
from tempfile import TemporaryDirectory
from contextlib import closing

os.environ.pop("DB_HOST", None)
import app

with TemporaryDirectory() as folder:
    os.environ["SQLITE_FILE"] = folder + "/test.db"
    app.init_db()
    app.init_db()
    with closing(app.connect()) as db:
        assert db.execute("SELECT COUNT(*) FROM `user`").fetchone()[0] == 3
        db.execute("INSERT INTO `user` VALUES (4, 'Minh & An')")
        db.commit()
    status = []
    body = app.home({}, lambda s, h: status.append(s))[0].decode()
    assert status == ["200 OK"] and "Minh &amp; An" in body
    print("OK: user(id,name) -> HTML")
