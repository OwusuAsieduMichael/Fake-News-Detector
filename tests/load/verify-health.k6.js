import http from "k6/http";
import { check, sleep } from "k6";

export const options = {
  vus: 20,
  duration: "30s",
  thresholds: {
    http_req_duration: ["p(95)<500"],
  },
};

const baseUrl = __ENV.GDTP_BASE_URL || "http://localhost:8080";

export default function () {
  const response = http.get(`${baseUrl}/v1/health`);
  check(response, {
    "health is 200": (r) => r.status === 200,
  });
  sleep(0.2);
}
