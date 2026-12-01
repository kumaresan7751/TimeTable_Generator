let state = JSON.parse(JSON.stringify(INITIAL_DATA));

function switchTab(tabId, btn) {
  document.querySelectorAll(".tab-content").forEach(el => el.classList.remove("active"));
  document.querySelectorAll(".tab-btn").forEach(el => el.classList.remove("active"));
  document.getElementById(tabId).classList.add("active");
  btn.classList.add("active");
}

function filterClassCard() {
  const selected = document.getElementById("classSelect").value;
  document.querySelectorAll("#class-view .tt-card").forEach(card => {
    if (selected === "ALL" || card.dataset.classId === selected) {
      card.style.display = "block";
    } else {
      card.style.display = "none";
    }
  });
}

function renderEditor() {
  // Classes
  const clsContainer = document.getElementById("classesList");
  clsContainer.innerHTML = state.classes.map((c, idx) => `
    <div class="chip">
      <span><strong>${c.id}</strong>: ${c.name} (${c.advisor})</span>
      <button onclick="removeClass(${idx})">×</button>
    </div>
  `).join("");

  // Faculty
  const facContainer = document.getElementById("facultyList");
  facContainer.innerHTML = state.faculty.map((f, idx) => `
    <div class="chip">
      <span><strong>${f.id}</strong>: ${f.name} [${f.short}]</span>
      <button onclick="removeFaculty(${idx})">×</button>
    </div>
  `).join("");

  // Labs
  const labContainer = document.getElementById("labsList");
  labContainer.innerHTML = state.labs.map((l, idx) => `
    <div class="chip">
      <span><strong>${l.id}</strong>: ${l.name}</span>
      <button onclick="removeLab(${idx})">×</button>
    </div>
  `).join("");

  // Dropdowns for adding subjects
  document.getElementById("subClass").innerHTML = state.classes.map(c =>
    `<option value="${c.id}">${c.id}</option>`
  ).join("");

  document.getElementById("subFaculty").innerHTML = state.faculty.map(f =>
    `<option value="${f.id}">${f.name} (${f.short})</option>`
  ).join("");

  document.getElementById("subLab").innerHTML = `<option value="">No Lab Required</option>` +
    state.labs.map(l => `<option value="${l.id}">${l.name}</option>`).join("");

  // Subjects Table
  const tbody = document.querySelector("#subjectsEditorTable tbody");
  tbody.innerHTML = state.subjects.map((s, idx) => `
    <tr>
      <td>${s.class_id}</td>
      <td><strong>${s.code}</strong></td>
      <td>${s.name}</td>
      <td>${s.type}</td>
      <td>${s.hours}</td>
      <td>${s.faculty_id}</td>
      <td>${s.lab_id || "-"}</td>
      <td><button class="btn btn-danger" style="padding:3px 8px;font-size:11px;" onclick="removeSubject(${idx})">Delete</button></td>
    </tr>
  `).join("");
}

function addClass() {
  const id = document.getElementById("newClassId").value.trim();
  const name = document.getElementById("newClassName").value.trim();
  const advisor = document.getElementById("newClassAdvisor").value.trim() || "Faculty Advisor";
  if (!id || !name) return alert("Enter Class ID and Class Name");
  state.classes.push({ id, name, advisor });
  document.getElementById("newClassId").value = "";
  document.getElementById("newClassName").value = "";
  document.getElementById("newClassAdvisor").value = "";
  renderEditor();
}
function removeClass(idx) { state.classes.splice(idx, 1); renderEditor(); }

function addFaculty() {
  const id = document.getElementById("newFacId").value.trim();
  const name = document.getElementById("newFacName").value.trim();
  const short = document.getElementById("newFacShort").value.trim();
  if (!id || !name || !short) return alert("Enter Faculty ID, Name, and Initials");
  state.faculty.push({ id, name, short });
  document.getElementById("newFacId").value = "";
  document.getElementById("newFacName").value = "";
  document.getElementById("newFacShort").value = "";
  renderEditor();
}
function removeFaculty(idx) { state.faculty.splice(idx, 1); renderEditor(); }

function addLab() {
  const id = document.getElementById("newLabId").value.trim();
  const name = document.getElementById("newLabName").value.trim();
  if (!id || !name) return alert("Enter Lab ID and Name");
  state.labs.push({ id, name });
  document.getElementById("newLabId").value = "";
  document.getElementById("newLabName").value = "";
  renderEditor();
}
function removeLab(idx) { state.labs.splice(idx, 1); renderEditor(); }

function addSubject() {
  const class_id = document.getElementById("subClass").value;
  const code = document.getElementById("subCode").value.trim();
  const name = document.getElementById("subName").value.trim();
  const type = document.getElementById("subType").value;
  const hours = parseInt(document.getElementById("subHours").value, 10) || 3;
  const faculty_id = document.getElementById("subFaculty").value;
  const lab_id = document.getElementById("subLab").value;
  if (!code || !name) return alert("Enter Subject Code and Title");
  state.subjects.push({ class_id, code, name, type, hours, faculty_id, lab_id });
  document.getElementById("subCode").value = "";
  document.getElementById("subName").value = "";
  renderEditor();
}
function removeSubject(idx) { state.subjects.splice(idx, 1); renderEditor(); }

async function saveAndGenerate() {
  state.college_name = document.getElementById("collegeName").value.trim();
  state.department = document.getElementById("deptName").value.trim();
  state.academic_year = document.getElementById("acadYear").value.trim();
  state.working_days = parseInt(document.getElementById("workingDays").value, 10);

  const res = await fetch("/api/data", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(state)
  });
  if (res.ok) {
    window.location.reload();
  } else {
    alert("Failed to save configuration.");
  }
}

function regenerateSchedule() {
  window.location.reload();
}

async function resetDefaultData() {
  if (!confirm("Reset all classes, faculty, and subjects back to default Tamil Nadu Engineering College sample data?")) return;
  const res = await fetch("/api/reset", { method: "POST" });
  if (res.ok) window.location.reload();
}

renderEditor();
