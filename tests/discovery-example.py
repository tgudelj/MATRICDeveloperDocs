"""Exercise the runnable discovery example against a harmless loopback peer."""

import json
from pathlib import Path
import socket
import subprocess
import sys


def main():
    """Verify actual bound-port advertisement, opaque identity and UTF-8 EOF framing."""
    example = Path(__file__).resolve().parents[1] / "examples/discovery/discover.py"
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as receiver:
        receiver.bind(("127.0.0.1", 0))
        receiver.settimeout(8)
        process = subprocess.Popen([sys.executable, str(example), "--server", "127.0.0.1",
                                    "--discovery-port", str(receiver.getsockname()[1]),
                                    "--reply-port", "0", "--client-id", "opaque-id-2", "--name", "CI-2"],
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            data, peer = receiver.recvfrom(65536)
            request = json.loads(data)
            assert request["clientId"] == "opaque-id-2" and request["clientName"] == "CI-2"
            assert 1 <= request["replyPort"] <= 65535
            with socket.create_connection((peer[0], request["replyPort"]), timeout=5) as connection:
                connection.sendall(json.dumps({"Name": "Fixture", "HTTPPort": 12345}).encode("utf-8"))
            stdout, stderr = process.communicate(timeout=8)
            assert process.returncode == 0, stderr
            assert '"serverIP": "127.0.0.1"' in stdout and '"HTTPPort": 12345' in stdout
            print("PASS discovery example: actual reply port, suffixed identity and complete server reply")
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()


if __name__ == "__main__":
    main()
