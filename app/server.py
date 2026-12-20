import json
import os
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit


def study_plan(minutes: int, topics: int) -> list[int]:
    if not 1 <= topics <= 100 or not topics <= minutes <= 1440:
        raise ValueError(
            "Use 1–100 topics and at least one minute per topic, up to 1440 minutes."
        )
    per_topic, extra = divmod(minutes, topics)
    return [per_topic + 1] * extra + [per_topic] * (topics - extra)


def response_for(target: str) -> tuple[HTTPStatus, dict]:
    try:
        url = urlsplit(target)
    except ValueError:
        return HTTPStatus.BAD_REQUEST, {"error": "Invalid request URL"}
    if url.path == "/health":
        return HTTPStatus.OK, {"status": "ok"}
    if url.path != "/plan":
        return HTTPStatus.NOT_FOUND, {"error": "Unknown endpoint"}

    try:
        params = parse_qs(url.query, strict_parsing=True, max_num_fields=2)
        if set(params) != {"minutes", "topics"}:
            raise ValueError("Provide minutes and topics as integers.")
        minutes = int(params["minutes"][0])
        topics = int(params["topics"][0])
        plan = study_plan(minutes, topics)
    except ValueError as error:
        return HTTPStatus.BAD_REQUEST, {"error": str(error)}

    return HTTPStatus.OK, {"minutes_per_topic": plan}


class StudyPlannerHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, document = response_for(self.path)
        body = json.dumps(document).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    with ThreadingHTTPServer(("0.0.0.0", port), StudyPlannerHandler) as server:
        server.serve_forever()
