"""Local-only HTTP server, Python 3.10+. No frontend installation required."""
import argparse,json,mimetypes,webbrowser
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from threading import Timer
from ui.api import dispatch

STATIC=Path(__file__).resolve().parent/'ui/static'

class Handler(BaseHTTPRequestHandler):
    def send_data(self,status,content,kind):
        self.send_response(status); self.send_header('Content-Type',kind); self.send_header('Content-Length',str(len(content))); self.send_header('X-Content-Type-Options','nosniff'); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(content)
    def do_GET(self):
        p={'/':'index.html','/app.js':'app.js','/style.css':'style.css'}.get(self.path)
        if p:
            f=STATIC/p; self.send_data(200,f.read_bytes(),(mimetypes.guess_type(f.name)[0] or 'text/plain')+'; charset=utf-8')
        else: self.send_data(404,b'Not found','text/plain')
    def do_POST(self):
        try:
            length=int(self.headers.get('Content-Length','0'))
            if not 0<length<=200000: raise ValueError('请求过大或为空')
            d=json.loads(self.rfile.read(length)); result=dispatch(self.path,d)
            self.send_data(200,json.dumps(result,ensure_ascii=False,allow_nan=False).encode(),'application/json; charset=utf-8')
        except (ValueError,KeyError,TypeError,ZeroDivisionError,ImportError) as e:
            msg='CP-SAT 需要安装 OR-Tools：python -m pip install -r requirements.txt' if isinstance(e,ImportError) else str(e)
            self.send_data(400,json.dumps({'error':msg},ensure_ascii=False).encode(),'application/json; charset=utf-8')
        except Exception as e:
            self.log_error('%s',e); self.send_data(500,b'{"error":"Internal server error; see terminal"}','application/json')

def main():
    parser=argparse.ArgumentParser(description='AP-Lab local web server'); parser.add_argument('--port',type=int,default=8501); parser.add_argument('--no-browser',action='store_true'); args=parser.parse_args()
    server=ThreadingHTTPServer(('127.0.0.1',args.port),Handler); url=f'http://127.0.0.1:{server.server_port}'; print(f'AP-Lab: {url}',flush=True)
    if not args.no_browser: Timer(.3,lambda:webbrowser.open(url)).start()
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
if __name__=='__main__': main()
