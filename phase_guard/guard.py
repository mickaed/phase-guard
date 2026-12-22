# -*- coding: utf-8 -*-
import json
import os
import urllib.request
import urllib.error
from typing import Dict, Any, Optional

class PhaseLoopException(RuntimeError):
    """Raised when Phase Supervisor detects an infinite loop or invariant breakdown."""
    def __init__(self, diagnosis: str, correction_vector: Optional[Dict[str, Any]] = None):
        super().__init__(f"[PhaseGuard Loop Intercepted]: {diagnosis}")
        self.diagnosis = diagnosis
        self.correction_vector = correction_vector or {}

class PhaseGuard:
    def __init__(
        self,
        api_key: Optional[str] = None,
        api_url: str = "https://semanticgyro.com",
        session_id: str = "default",
        raise_on_deny: bool = True
    ):
        self.api_key = api_key or os.getenv("PHASE_SUPERVISOR_KEY", "free_tier")
        self.api_url = api_url.rstrip("/")
        self.session_id = session_id
        self.raise_on_deny = raise_on_deny

    def evaluate(self, step_text: str) -> Dict[str, Any]:
        url = f"{self.api_url}/v1/supervisor/evaluate"
        payload = json.dumps({
            "step_text": step_text,
            "session_id": self.session_id
        }).encode("utf-8")

        req = urllib.request.Request(
            url,
            data=payload,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}"
            },
            method="POST"
        )

        try:
            with urllib.request.urlopen(req, timeout=5) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 402:
                raise RuntimeError("PhaseGuard: Quota exhausted or payment required (HTTP 402). Top up via USDC or BYOK.")
            raise RuntimeError(f"PhaseGuard API HTTP {e.code}: {e.read().decode('utf-8', errors='ignore')}")
        except Exception as e:
            raise RuntimeError(f"PhaseGuard connection failed: {e}")

        status = data.get("status")
        if status in ("DENY", "CORRECTION") and self.raise_on_deny:
            diag = data.get("diagnosis", "Loop detected")
            corr = data.get("correction_vector")
            raise PhaseLoopException(diag, corr)

        return data

    def __call__(self, fn):
        """Decorator for step execution functions."""
        def wrapper(*args, **kwargs):
            step_summary = f"call:{fn.__name__} args={args[:2] if args else ''} kwargs={list(kwargs.keys())}"
            verdict = self.evaluate(step_summary)
            return fn(*args, **kwargs)
        return wrapper