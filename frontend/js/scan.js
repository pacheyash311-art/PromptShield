const $ = (id) => document.getElementById(id);

$("scan").onclick = async () => {
  const box = $("result");
  try {
    const res = await fetch("/api/scan", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text: $("text").value }),
    });
    const data = await res.json();
    box.className = data.verdict || "";
    box.textContent = data.error || `${data.verdict}, risk ${data.score}/100. ${data.reasons.join("; ")}`;
  } catch {
    box.textContent = "Server not reachable. Run backend/app.py and try again.";
  }
};
