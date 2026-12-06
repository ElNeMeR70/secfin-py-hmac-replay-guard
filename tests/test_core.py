import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        import hmac, hashlib; sig = hmac.new(b'k', b'100.ok', hashlib.sha256).hexdigest(); self.assertTrue(core.verify_webhook('k', 100, 'ok', sig, 120))
if __name__=='__main__': unittest.main()
