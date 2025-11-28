import http from "k6/http";

export let options = {
  stages: [
    { duration: "30s", target: 20 },
    { duration: "30s", target: 50 },
    { duration: "30s", target: 100 },
    { duration: "30s", target: 150 },
    { duration: "30s", target: 200 },
  ],
};

export default function () {
  http.get("https://sontixmanager.com/panel.html");
}
