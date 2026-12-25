let currentSkill = "";

async function postJson(url, data) {
  const r = await fetch(url, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(data)
  });
  return r.json();
}

document.querySelectorAll("#interests button").forEach(btn => {
  btn.onclick = async () => {
    const data = await postJson("/api/skills", {interest: btn.dataset.interest});
    const box = document.getElementById("skills");
    box.innerHTML = "<p>Pick a skill:</p>";
    data.skills.forEach(skill => {
      const b = document.createElement("button");
      b.textContent = skill;
      b.onclick = () => loadPath(skill);
      box.appendChild(b);
    });
  };
});

async function loadPath(skill) {
  currentSkill = skill;
  const data = await postJson("/api/path", {skill});
  document.getElementById("pathCard").hidden = false;
  document.getElementById("skillTitle").textContent = skill;
  document.getElementById("steps").innerHTML =
    data.steps.map(s => `<li><label><input type="checkbox"> ${s}</label></li>`).join("");
  document.getElementById("resources").innerHTML =
    data.resources.map(r => `<li><a href="${r.url}" target="_blank" rel="noopener">${r.name}</a></li>`).join("");
}

document.getElementById("askBtn").onclick = async () => {
  const q = document.getElementById("question").value;
  const data = await postJson("/api/chat", {question: q, skill: currentSkill});
  document.getElementById("answer").textContent = data.answer || data.message;
};

document.getElementById("payBtn").onclick = async () => {
  const data = await postJson("/api/payment/test", {});
  document.getElementById("payMsg").textContent = data.message;
  document.getElementById("certBtn").disabled = false;
};

document.getElementById("certBtn").onclick = () => {
  const name = prompt("Your name for the certificate") || "Student";
  const text = `Certificate of Completion\n\n${name}\ncompleted ${currentSkill || "a skill"} with Student Skill Agent.\nProject certificate — not an accredited qualification.`;
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([text], {type: "text/plain"}));
  a.download = "certificate.txt";
  a.click();
};
