async function analyze() {
  const text = document.getElementById("text").value;

  if (!text.trim()) {
    alert("Please enter text");
    return;
  }

  const response = await fetch("/analyze", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ text })
  });

  const data = await response.json();

  document.getElementById("result").classList.remove("hidden");

  document.getElementById("lang").innerText = data.detected_language || "-";
  document.getElementById("translated").innerText = data.translated_text;
  document.getElementById("sentiment").innerText = data.sentiment;
  document.getElementById("confidence").innerText = data.confidence;
}
