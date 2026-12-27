import unittest, os, json, http.client, threading, base64
from unittest.mock import patch
import server

class Tests(unittest.TestCase):
 def setUp(self):
  self.e=patch.dict(os.environ, {'ACE_PASSWORD':'synthetic-password'},clear=True);self.e.start()
  self.http=server.ThreadingHTTPServer(('127.0.0.1',0),server.Handler)
  self.thread=threading.Thread(target=self.http.serve_forever,daemon=True);self.thread.start()
  self.port=self.http.server_address[1]
 def tearDown(self):
  self.http.shutdown();self.http.server_close();self.thread.join();self.e.stop()
 def req(self,method,path,data=None,auth=True,extra=None):
  h={}
  if auth:h['Authorization']='Basic '+base64.b64encode(b'ace:synthetic-password').decode()
  if data is not None:h['Content-Type']='application/json'
  h.update(extra or {})
  c=http.client.HTTPConnection('127.0.0.1',self.port,timeout=3)
  c.request(method,path,body=None if data is None else json.dumps(data),headers=h)
  r=c.getresponse();body=r.read();status=r.status;c.close();return status,body
 def test_health_and_denial(self):
  self.assertEqual(self.req('GET','/health',auth=False)[0],200)
  self.assertEqual(self.req('GET','/',auth=False)[0],401)
  self.assertEqual(self.req('GET','/api/status',auth=False)[0],401)
 def test_page_and_status(self):
  self.assertIn(b'V3 CLOUD EDITION',self.req('GET','/')[1])
  self.assertEqual(json.loads(self.req('GET','/api/status')[1]),{'openai':False,'claude':False,'gemini':False})
 def test_fail_closed(self):
  with patch.dict(os.environ,{'ACE_PASSWORD':''}):
   self.assertEqual(self.req('GET','/')[0],401)
 def test_consent_invalid(self):
  self.assertEqual(self.req('POST','/api/analyze',{'evidence':'test','providers':['openai'],'consent':False})[0],400)
  self.assertEqual(self.req('POST','/api/analyze',{'evidence':'test','providers':['invalid'],'consent':True})[0],400)
 def test_origin(self):
  self.assertEqual(self.req('POST','/api/analyze',{'evidence':'test','providers':['openai'],'consent':True},extra={'Origin':'https://example.invalid'})[0],403)
 def test_unconfigured(self):
  code,body=self.req('POST','/api/analyze',{'evidence':'test','providers':['openai'],'consent':True})
  self.assertEqual(code,200);self.assertEqual(json.loads(body)['openai']['status'],'not configured')
 def test_parallel_adapter_dispatch_mock(self):
  with patch.object(server,'call',side_effect=lambda provider,evidence:{'status':'ok','analysis':provider+' simulated'}) as f:
   code,body=self.req('POST','/api/analyze',{'evidence':'test','providers':['openai','claude','gemini'],'consent':True})
   self.assertEqual(code,200);self.assertEqual(f.call_count,3);self.assertEqual(json.loads(body)['gemini']['analysis'],'gemini simulated')
if __name__=='__main__':unittest.main()
