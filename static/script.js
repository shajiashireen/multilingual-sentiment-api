async function analyze() {
  const text = document.getElementById("text").value;

  if (!text.trim()) {
    alert("Please enter text");
    return;
  }

  document.getElementById("loader").classList.remove("hidden");
  document.getElementById("result").classList.add("hidden");

  const response = await fetch("/analyze", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text })
  });

  const data = await response.json();

  document.getElementById("lang").innerText = data.language;
  document.getElementById("translated").innerText = data.translated_text;
  document.getElementById("sentiment").innerText = data.sentiment;
  document.getElementById("confidence").innerText = data.confidence;

  document.getElementById("loader").classList.add("hidden");
  document.getElementById("result").classList.remove("hidden");
}
