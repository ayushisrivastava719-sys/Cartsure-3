const ZAPIER_WEBHOOK_URL = "https://hooks.zapier.com/hooks/catch/29893167/4iud78v/";

async function sendScenario(scenarioName) {
  const statusBox = document.getElementById("statusBox");
  statusBox.className = "status-box";
  statusBox.textContent = `[Sending] Scenario: "${scenarioName}" → Zapier Webhook...`;

  try {
    const targetUrl = `${ZAPIER_WEBHOOK_URL}?scenario=${encodeURIComponent(scenarioName)}`;
    await fetch(targetUrl, {
      method: "GET",
      mode: "no-cors"
    });

    const time = new Date().toLocaleTimeString();
    statusBox.className = "status-box status-success";
    statusBox.textContent = `[${time}] SUCCESS!\nScenario "${scenarioName}" sent to Zapier.\nAb Zapier ke "Zap History" tab mein jakar Gemini ka 3-agent alert check karein.`;
  } catch (err) {
    statusBox.className = "status-box status-error";
    statusBox.textContent = `[ERROR] Webhook call fail hui: ${err.message}`;
  }
}

function sendCustomScenario() {
  const input = document.getElementById("customScenario");
  const val = input.value.trim();
  if (!val) {
    alert("Pehle koi scenario naam likhein!");
    return;
  }
  sendScenario(val);
  input.value = "";
}
