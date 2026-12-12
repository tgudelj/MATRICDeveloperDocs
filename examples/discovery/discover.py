"""Discover a MATRIC server using the optional TCP reply port (Desktop 2.9.38+)."""

import argparse
import errno
import json
import socket


def main():
    """Keep the chosen listener bound throughout discovery and user authorization."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--server", default="255.255.255.255")
    parser.add_argument("--discovery-port", type=int, default=50227)
    parser.add_argument("--reply-port", type=int, default=50229)
    parser.add_argument("--client-id", required=True, help="Stable opaque device identity")
    parser.add_argument("--name", default=socket.gethostname())
    args = parser.parse_args()
    if not 0 <= args.reply_port <= 65535 or not 1 <= args.discovery_port <= 65535:
        parser.error("Reply port must be 0..65535; discovery port must be 1..65535")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            listener.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        try:
            listener.bind(("0.0.0.0", args.reply_port))
        except OSError as error:
            if args.reply_port != 50229 or error.errno not in (errno.EADDRINUSE, errno.EACCES):
                raise
            listener.bind(("0.0.0.0", 0))
        listener.listen()
        request = dict(clientName=args.name, clientId=args.client_id, version="1.6",
                       versionCode="168", matricVersion=3, replyPort=listener.getsockname()[1])
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sender:
            sender.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
            sender.sendto(json.dumps(request).encode("utf-8"), (args.server, args.discovery_port))
        print("Waiting for server reply and approval on TCP", request["replyPort"], flush=True)
        connection, peer = listener.accept()
        with connection:
            connection.settimeout(5)
            data = bytearray()
            while True:
                chunk = connection.recv(4096)
                if not chunk:
                    break
                data.extend(chunk)
                if len(data) > 65536:
                    raise ValueError("Server reply exceeds 64 KiB")
        print(json.dumps(dict(serverIP=peer[0], server=json.loads(data)), indent=2))


if __name__ == "__main__":
    main()
