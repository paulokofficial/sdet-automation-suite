import http from "k6/http";
import { sleep } from "k6";

export const options = {
  vus: 50,          // 50 users równocześnie
  duration: "3m",   // 3 minuty
};

export default function () {
  http.get("https://sontixmanager.com/");
  sleep(1);
}
