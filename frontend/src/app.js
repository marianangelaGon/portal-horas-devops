async function cargarEstado() {
  const badge = document.getElementById("service-status");
  try {
    const res = await fetch("/api/health");
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    badge.textContent = `Servicio ${data.status.toUpperCase()} · ${data.service} v${data.version}`;
    badge.className = "status-badge status-ok";
  } catch (err) {
    badge.textContent = "API no disponible";
    badge.className = "status-badge status-error";
  }
}

async function cargarHoras() {
  const tbody = document.getElementById("appointments-body");
  try {
    const res = await fetch("/api/appointments");
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    tbody.innerHTML = data.appointments
      .map(
        (item) => `
        <tr>
          <td>${item.id}</td>
          <td>${item.specialty}</td>
          <td>${item.center}</td>
          <td>${item.slot}</td>
          <td>${item.available ? "Disponible" : "Reservado"}</td>
        </tr>`
      )
      .join("");
  } catch (err) {
    tbody.innerHTML = `<tr><td colspan="5">No se pudieron cargar los horarios desde /api/appointments.</td></tr>`;
  }
}

function actualizarTodo() {
  cargarEstado();
  cargarHoras();
}

document.getElementById("refresh-btn").addEventListener("click", actualizarTodo);
document.addEventListener("DOMContentLoaded", actualizarTodo);