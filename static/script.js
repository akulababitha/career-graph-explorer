function setStatus(message, show=true) {
  const box = document.getElementById("status");
  box.textContent = message;
  box.classList.toggle("hidden", !show);
}

function fillList(id, values) {
  const el = document.getElementById(id);
  el.innerHTML = "";
  if (!values || values.length === 0) {
    el.innerHTML = "<div>No results found.</div>";
    return;
  }
  values.forEach(value => {
    const item = document.createElement("div");
    item.textContent = value;
    el.appendChild(item);
  });
}

async function explore() {
  const role = document.getElementById("role").value;
  const results = document.getElementById("results");

  if (!role) {
    setStatus("Please select a role.");
    results.classList.add("hidden");
    return;
  }

  setStatus("Loading career graph...");
  results.classList.add("hidden");

  try {
    const response = await fetch(`/api/explore?role=${encodeURIComponent(role)}`);
    const data = await response.json();

    if (!response.ok) {
      setStatus(data.error || "No career path found.");
      return;
    }

    setStatus("", false);
    document.getElementById("roleTitle").textContent = data.role;
    fillList("skills", data.skills.map(s => {
      const span = document.createElement("span");
      return s;
    }));
    document.getElementById("skills").innerHTML = "";
    data.skills.forEach(skill => {
      const span = document.createElement("span");
      span.className = "chip";
      span.textContent = skill;
      document.getElementById("skills").appendChild(span);
    });

    fillList("related", data.related_roles);
    fillList("courses", data.courses);
    fillList("companies", data.companies);
    results.classList.remove("hidden");
  } catch (error) {
    setStatus("Unable to connect to the career graph right now.");
  }
}
