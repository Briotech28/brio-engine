"""Existing endpoint behavior with isolated import and DB doubles, offline."""
import importlib.util
import os
from pathlib import Path
import types
import unittest
from unittest.mock import MagicMock, patch


class Phase0API(unittest.TestCase):
    def setUp(self):
        fake_fastapi = types.ModuleType("fastapi")
        fake_app = MagicMock()
        fake_app.get.side_effect = lambda path: lambda function: function
        fake_fastapi.FastAPI = MagicMock(return_value=fake_app)
        fake_fastapi.Response = MagicMock
        fake_fastapi.status = types.SimpleNamespace(HTTP_503_SERVICE_UNAVAILABLE=503)
        fake_psycopg = types.ModuleType("psycopg")
        fake_psycopg.connect = MagicMock()
        spec = importlib.util.spec_from_file_location(
            "phase0_under_test", Path(__file__).resolve().parents[1] / "api/main.py"
        )
        self.api = importlib.util.module_from_spec(spec)
        with patch.dict("sys.modules", {"fastapi": fake_fastapi, "psycopg": fake_psycopg}):
            spec.loader.exec_module(self.api)
        self.connect = fake_psycopg.connect
        self.environment = {
            "POSTGRES_DB": "fixture_db", "POSTGRES_USER": "fixture_user",
            "POSTGRES_PASSWORD": "".join(["synthetic", "-offline-only"]),
        }

    def test_health_does_not_connect(self):
        self.assertEqual(self.api.health(), {"status": "ok", "service": "brio-api"})
        self.connect.assert_not_called()

    def test_ready_executes_probe_and_closes_contexts(self):
        response = types.SimpleNamespace(status_code=200)
        with patch.dict(os.environ, self.environment, clear=True):
            result = self.api.ready(response)
        self.assertEqual(result, {"status": "ready", "service": "brio-api", "database": "reachable"})
        self.assertEqual(response.status_code, 200)
        self.connect.assert_called_once_with(
            host="postgres", port=5432, dbname="fixture_db", user="fixture_user",
            password=self.environment["POSTGRES_PASSWORD"], connect_timeout=3,
        )
        connection = self.connect.return_value.__enter__.return_value
        cursor = connection.cursor.return_value.__enter__.return_value
        cursor.execute.assert_called_once_with("SELECT 1;")
        cursor.fetchone.assert_called_once_with()
        connection.cursor.return_value.__exit__.assert_called_once()
        self.connect.return_value.__exit__.assert_called_once()

    def test_ready_failure_is_generic_and_503(self):
        for failure in ("connect", "query", "fetch", "missing_config", "invalid_port"):
            with self.subTest(failure=failure):
                self.connect.reset_mock(side_effect=True)
                cursor = self.connect.return_value.__enter__.return_value.cursor.return_value.__enter__.return_value
                cursor.execute.side_effect = None
                cursor.fetchone.side_effect = None
                env = dict(self.environment)
                error = RuntimeError("sensitive detail must not escape")
                if failure == "connect":
                    self.connect.side_effect = error
                elif failure == "query":
                    cursor.execute.side_effect = error
                elif failure == "fetch":
                    cursor.fetchone.side_effect = error
                elif failure == "missing_config":
                    env = {}
                else:
                    env["POSTGRES_PORT"] = "invalid"
                response = types.SimpleNamespace(status_code=200)
                with patch.dict(os.environ, env, clear=True):
                    result = self.api.ready(response)
                self.assertEqual(response.status_code, 503)
                self.assertEqual(result, {"status": "not_ready", "service": "brio-api", "database": "unreachable"})
                if failure in {"missing_config", "invalid_port"}:
                    self.connect.assert_not_called()

    def test_explicit_host_and_port(self):
        with patch.dict(os.environ, {**self.environment, "POSTGRES_HOST": "fixture-host", "POSTGRES_PORT": "6543"}, clear=True):
            self.api.ready(types.SimpleNamespace(status_code=200))
        self.assertEqual(self.connect.call_args.kwargs["host"], "fixture-host")
        self.assertEqual(self.connect.call_args.kwargs["port"], 6543)
