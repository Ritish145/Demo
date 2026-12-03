import os
import unittest

from app.main import build_response


class BuildResponseTests(unittest.TestCase):
    def test_health(self):
        status, body = build_response("/health")
        self.assertEqual(status, 200)
        self.assertEqual(body, {"status": "ok"})

    def test_root_uses_environment_variables(self):
        os.environ["GREETING"] = "Hi"
        os.environ["APP_ENV"] = "dev"
        try:
            status, body = build_response("/")
        finally:
            del os.environ["GREETING"]
            del os.environ["APP_ENV"]
        self.assertEqual(status, 200)
        self.assertEqual(body["message"], "Hi")
        self.assertEqual(body["environment"], "dev")

    def test_unknown_path_is_404(self):
        status, _ = build_response("/nope")
        self.assertEqual(status, 404)


if __name__ == "__main__":
    unittest.main()
