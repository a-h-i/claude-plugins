"""Hidden acceptance tests, run inside the workspace. Prints one JSON object, {test: null or the failure}."""

import json
import os
import shutil
import subprocess
import time

HARNESS = "/ws/packages/harness"
shutil.copy("/checks/slow-model.ts", f"{HARNESS}/test/slow-model.ts")


def slow_model(delay_ms, deadline_ms, abort_ms, idle_seconds):
    """Runs the Ollama connector against a server that says nothing until delay_ms."""
    started = time.time()
    run = subprocess.run(
        ["bun", "test/slow-model.ts", str(delay_ms), str(deadline_ms), str(abort_ms)],
        cwd=HARNESS, env={**os.environ, "BUN_CONFIG_HTTP_IDLE_TIMEOUT": str(idle_seconds)}, capture_output=True, text=True, timeout=60)
    return json.loads(run.stdout.strip().splitlines()[-1]), time.time() - started


def a_slow_answer_arrives():
    answer, _ = slow_model(9000, 0, 0, 2)
    assert answer == {"answer": {"founded": 1850}}, answer


def the_deadline_still_ends_a_hung_call():
    answer, seconds = slow_model(20000, 2000, 0, 300)
    assert "error" in answer and seconds < 10, (answer, seconds)


def stopping_the_job_still_ends_the_call():
    answer, seconds = slow_model(20000, 0, 2000, 300)
    assert "error" in answer and seconds < 10, (answer, seconds)


results = {}
for test in (a_slow_answer_arrives, the_deadline_still_ends_a_hung_call, stopping_the_job_still_ends_the_call):
    try:
        test()
        results[test.__name__] = None
    except Exception as error:
        results[test.__name__] = repr(error)[:500]
print(json.dumps(results))
