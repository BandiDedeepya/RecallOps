"""Offline test suite; a fake Hindsight server validates request wiring, not the real cloud."""
import unittest, threading, json
from unittest.mock import patch
from http.server import HTTPServer, BaseHTTPRequestHandler
import app

class Fake(BaseHTTPRequestHandler):
    routes=[]
    def do_POST(self):
        data=json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.routes.append((self.path,data,self.headers.get("Authorization")))
        if self.path.endswith("/recall"):
            result={"results":[{"text":"INC-104 verified pool saturation","type":"experience","id":"test-1"}]}
        elif self.path.endswith("/reflect"): result={"text":"Check pool saturation; hypothesis only."}
        else: result={"success":True}
        self.send_response(200);self.send_header("Content-Type","application/json");self.end_headers();self.wfile.write(json.dumps(result).encode())
    def log_message(self,*args): pass

class TestRecallOps(unittest.TestCase):
    def test_preview_learning(self):
        with patch.object(app,"SAMPLE",True),patch.object(app,"preview_records",[]):
            self.assertEqual(app.analyze(app.CASE)["memories"],[])
            app.retain(app.SEEDS)
            self.assertIn("INC-104",app.analyze(app.CASE)["memories"][0]["text"])
    def test_live_wiring(self):
        server=HTTPServer(("127.0.0.1",0),Fake)
        thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        try:
            with patch.object(app,"BASE",f"http://127.0.0.1:{server.server_port}"),patch.object(app,"KEY","test-secret"),patch.object(app,"SAMPLE",False):
                self.assertEqual(app.retain(app.SEEDS)["mode"],"live")
                result=app.analyze(app.CASE)
                self.assertEqual(result["mode"],"live")
                self.assertEqual(result["memories"][0]["id"],"test-1")
                self.assertIn("hypothesis",result["answer"])
                self.assertEqual([x[0].split("/")[-1] for x in Fake.routes],["memories","recall","reflect"])
                self.assertTrue(all(x[2]=="Bearer test-secret" for x in Fake.routes))
                self.assertIn("INC-104",Fake.routes[-1][1]["context"])
        finally: server.shutdown();server.server_close();thread.join()
if __name__=="__main__": unittest.main()
