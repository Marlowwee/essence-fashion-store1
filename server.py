"""CHRONOVA demo backend. Run: python server.py"""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import sqlite3, json, hashlib, os
ROOT=Path(__file__).parent
DB=ROOT/'shop.db'
def connect():
    db=sqlite3.connect(DB); db.row_factory=sqlite3.Row; return db
def initialize():
    with connect() as db: db.executescript((ROOT/'database.sql').read_text(encoding='utf-8'))
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs): super().__init__(*args,directory=str(ROOT),**kwargs)
    def reply(self,status,data):
        body=json.dumps(data).encode()
        self.send_response(status); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body)
    def body(self):
        return json.loads(self.rfile.read(int(self.headers.get('Content-Length','0'))) or b'{}')
    def do_GET(self):
        if self.path=='/api/products':
            with connect() as db: rows=db.execute('SELECT id,name,category,price,image_url,description,tag FROM products ORDER BY id').fetchall()
            return self.reply(200,{'products':[dict(r) for r in rows]})
        if self.path=='/api/health': return self.reply(200,{'status':'ok','database':'SQLite'})
        return super().do_GET()
    def do_POST(self):
        if self.path!='/api/register': return self.reply(404,{'error':'Endpoint not found'})
        try:
            data=self.body(); name=data.get('name','').strip(); email=data.get('email','').strip().lower(); password=data.get('password','')
            if len(name)<2 or '@' not in email or len(password)<8: return self.reply(400,{'error':'Enter a name, valid email and password of at least 8 characters.'})
            digest=hashlib.sha256(password.encode()).hexdigest()
            with connect() as db: cur=db.execute('INSERT INTO users(name,email,password_hash) VALUES(?,?,?)',(name,email,digest)); user_id=cur.lastrowid
            return self.reply(201,{'message':'Account created','user_id':user_id})
        except sqlite3.IntegrityError: return self.reply(409,{'error':'This email is already registered.'})
        except (ValueError,TypeError): return self.reply(400,{'error':'Invalid JSON data.'})
if __name__=='__main__':
    initialize(); port=int(os.environ.get('PORT','8000')); print(f'CHRONOVA running at http://localhost:{port}'); ThreadingHTTPServer(('0.0.0.0',port),Handler).serve_forever()
