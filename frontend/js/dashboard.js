const $ = (id) => document.getElementById(id);
const get = async (url) => (await fetch(url)).json();

async function load() {
  const [stats, rows] = await Promise.all([get("/api/stats"), get("/api/history")]);
  $("stats").textContent = stats.map((s) => `${s.verdict}: ${s.total}`).join(", ") || "No checks yet.";
  $("history").replaceChildren(...rows.map((r) => {
    const li = document.createElement("li");
    li.textContent = `${r.verdict} (${r.score}): ${r.text.slice(0, 80)}`;
    return li;
  }));
}

$("clear").onclick = async (e) => {
  if (e.target.textContent === "Delete history") {
    e.target.textContent = "Click again to delete";
    return;
  }
  await fetch("/api/history", { method: "DELETE", headers: { "Content-Type": "application/json" } });
  e.target.textContent = "Delete history";
  load();
};

load();
