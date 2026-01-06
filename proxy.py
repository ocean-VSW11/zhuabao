from mitmproxy import http
from mitmproxy import ctx
import json

class Capture:
    def request(self, flow: http.HTTPFlow):
        req = flow.request

        ctx.log.info("====== REQUEST ======")
        ctx.log.info(f"{req.method} {req.pretty_url}")
        ctx.log.info(f"Headers: {dict(req.headers)}")

        if req.content:
            try:
                body = req.content.decode("utf-8", errors="ignore")
                ctx.log.info(f"Body: {body}")
            except Exception:
                ctx.log.info("Body: <binary>")

    def response(self, flow: http.HTTPFlow):
        resp = flow.response

        ctx.log.info("====== RESPONSE ======")
        ctx.log.info(f"Status: {resp.status_code}")
        ctx.log.info(f"Headers: {dict(resp.headers)}")

addons = [
    Capture()
]
