import http from "k6/http";
import { sleep, check } from "k6";

export let options = {
  vus: 50,          // równocześnie 50 użytkowników
  duration: "1m",   // przez minutę
};

export default function () {
  let res = http.get("https://sontixmanager.com/index.html");

  check(res, {
    "status 200": (r) => r.status === 200,
    "body not empty": (r) => r.body.length > 500,
    "responded < 600ms": (r) => r.timings.duration < 600,
  });

  sleep(1);
}
