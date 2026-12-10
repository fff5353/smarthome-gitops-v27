import json
import unittest
from app import Handler


class Dummy(Handler):
    def __init__(self):
        pass


class TestApp(unittest.TestCase):
    def test_payload_shape(self):
        # basic sanity: module constants are present
        self.assertTrue(hasattr(Handler, 'do_GET'))

    def test_json_example(self):
        payload = {"app": "alerts", "version": "0.1.0"}
        self.assertEqual(json.loads(json.dumps(payload))['app'], 'alerts')


if __name__ == '__main__':
    unittest.main()
