async function fetchStatus() {
    const res = await axios.get("/api/status");
    const data = res.data;
    const table = document.getElementById("statusTable");
    table.innerHTML = "";

    for (let [url, info] of Object.entries(data)) {
        // Compute badge class
        let badgeClass = "bg-danger"; // default red
        if (info.status.includes("UP") && !info.status.includes("Blocked")) badgeClass = "bg-success";
        else if (info.status.includes("Blocked")) badgeClass = "bg-warning text-dark";

        // Compute response time color
        let rtColor = "black";
        if (info.response_time !== null) {
            if (info.response_time < 200) rtColor = "green";
            else if (info.response_time < 500) rtColor = "orange";
            else rtColor = "red";
        }

        // Add row
        table.innerHTML += `
        <tr>
            <td><a href="${url}" target="_blank">${url}</a></td>
            <td><span class="badge ${badgeClass}">${info.status}</span></td>
            <td style="color:${rtColor}; font-weight:bold;">${info.response_time || "-"}</td>
            <td>
                <div class="progress">
                    <div class="progress-bar" role="progressbar" 
                         style="width: ${info.uptime}%;"
                         aria-valuenow="${info.uptime}" aria-valuemin="0" aria-valuemax="100">
                      ${info.uptime}%
                    </div>
                </div>
            </td>
            <td>${info.last_checked}</td>
            <td>
                <button class="btn btn-sm btn-outline-danger" onclick="removeUrl('${url}')">Remove</button>
                <button class="btn btn-sm btn-outline-primary" onclick="manualCheck('${url}')">Check Now</button>
            </td>
        </tr>`;
    }
}


async function addUrl() {
    const url = document.getElementById("newUrl").value.trim();
    if (!url) return;
    await axios.post("/api/urls", { url });
    document.getElementById("newUrl").value = "";
    await fetchStatus();
}

async function removeUrl(url) {
    await axios.delete("/api/urls", { data: { url } });
    await fetchStatus();
}

setInterval(fetchStatus, 10000); // refresh every 10 sec
window.onload = fetchStatus;
