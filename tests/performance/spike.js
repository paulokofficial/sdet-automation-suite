import http from "k6/http";
import { sleep } from "k6";

export let options = {
  stages: [
    { duration: "5s", target: 0 },
    { duration: "3s", target: 200 }, // spike
    { duration: "20s", target: 0 },
  ],
};

export default function () {
  http.get("https://sontixmanager.com/index.html");
  sleep(1);
}
