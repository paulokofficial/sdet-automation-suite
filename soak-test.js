import http from "k6/http";
import { sleep } from "k6";

export const options = {
  vus: 10,
  duration: "10m",   // 10 minut
};

export default function () {
  http.get("https://sontixmanager.com/");
  sleep(1);
}
