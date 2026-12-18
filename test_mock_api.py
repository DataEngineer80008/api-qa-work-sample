import unittest
import sqlite3
from pathlib import Path
from mock_api import respond

AUTH = "Bearer demo-token"
PATH = "/v1/subscriptions/"

class ContractTests(unittest.TestCase):
    def test_active(self):
        self.assertEqual(respond("GET",PATH+"sub-1001",AUTH),(200,{"id":"sub-1001","status":"ACTIVE","plan":"STANDARD"}))
    def test_expired(self):
        self.assertEqual(respond("GET",PATH+"sub-1002",AUTH),(200,{"id":"sub-1002","status":"EXPIRED","plan":"STANDARD"}))
    def test_missing_token(self):
        self.assertEqual(respond("GET",PATH+"sub-1001",None),(401,{"error":"UNAUTHORIZED"}))
    def test_invalid_token(self):
        self.assertEqual(respond("GET",PATH+"sub-1001","Bearer invalid"),(401,{"error":"UNAUTHORIZED"}))
    def test_unknown_id(self):
        self.assertEqual(respond("GET",PATH+"sub-9999",AUTH),(404,{"error":"SUBSCRIPTION_NOT_FOUND"}))
    def test_unsupported_method(self):
        self.assertEqual(respond("POST",PATH+"sub-1001",AUTH),(405,{"error":"METHOD_NOT_ALLOWED"}))
    def test_invalid_route(self):
        self.assertEqual(respond("GET","/v1/unknown",AUTH),(404,{"error":"NOT_FOUND"}))
    def test_sql_consistency(self):
        with sqlite3.connect(":memory:") as db:
            db.executescript(Path(__file__).with_name("database.sql").read_text())
            for id_,status,plan in db.execute("SELECT id,status,plan FROM subscriptions"):
                self.assertEqual(respond("GET",PATH+id_,AUTH),(200,{"id":id_,"status":status,"plan":plan}))

if __name__ == "__main__":
    unittest.main()
