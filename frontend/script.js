// ============================================================
// 1. SEARCH PERSON / CASE / PHONE / VEHICLE / LOCATION
// ============================================================

async function searchPerson(event) {

    event.preventDefault();

    const query = document
        .getElementById("personSearch")
        .value
        .trim();

    if (query === "") {
        alert("Please enter something to search.");
        return;
    }

    let endpoint;

    // Detect the entity type

    if (query.toLowerCase().startsWith("person_")) {

        endpoint =
            `/investigate/person/${encodeURIComponent(query)}`;

    } else if (query.toLowerCase().startsWith("case_")) {

        endpoint =
            `/investigate/case/${encodeURIComponent(query)}`;

    } else if (query.toLowerCase().startsWith("phone_")) {

        endpoint =
            `/investigate/phone/${encodeURIComponent(query)}`;

    } else if (query.toLowerCase().startsWith("vehicle_")) {

        endpoint =
            `/investigate/vehicle/${encodeURIComponent(query)}`;

    } else {

        // Normal names use the network API
        endpoint =
            `/network/person/${encodeURIComponent(query)}`;
    }

    try {

        const response =
            await fetch(endpoint);

        const data =
            await response.json();

        if (!response.ok) {

            alert(data.error || "Person not found.");
            return;
        }

        // Normal person search opens network analysis
        if (data.nodes && data.edges) {

            window.location.href =
                `network.html?person=${encodeURIComponent(data.person)}`;

        } else {

            displayResult(data);

        }

    } catch (error) {

        console.error(error);

        alert(
            "Could not connect to the ZYPHORA backend."
        );
    }
}


// ============================================================
// 2. DISPLAY SEARCH RESULT
// ============================================================

function displayResult(data) {

    const profile =
        document.querySelector(".profile");

    profile.innerHTML = "";


    const leftBox =
        document.createElement("div");

    leftBox.className = "box";


    const rightBox =
        document.createElement("div");

    rightBox.className = "box";


    // ========================================================
    // PERSON
    // ========================================================

    if (data.Person) {

        leftBox.innerHTML = `

            <div class="profile-icon">👤</div>

            <h2>${data.Person}</h2>

            <p class="danger">
                INVESTIGATION RESULT
            </p>

            <hr>

            <p>
                <b>Phones:</b>
                ${data.Phones.length}
            </p>

            <p>
                <b>Vehicles:</b>
                ${data.Vehicles.length}
            </p>

            <p>
                <b>Cases:</b>
                ${data.Cases.length}
            </p>

            <p>
                <b>Locations:</b>
                ${data.Locations.length}
            </p>

        `;


        rightBox.innerHTML = `

            <h2>Connected Entities</h2>

            <hr>


            <h3>📱 Phones</h3>

            <p>
                ${data.Phones.join(", ")}
            </p>


            <br>


            <h3>🚗 Vehicles</h3>

            <p>
                ${data.Vehicles.join(", ")}
            </p>


            <br>


            <h3>📁 Cases</h3>

            <p>
                ${data.Cases.join(", ")}
            </p>


            <br>


            <h3>📍 Locations</h3>

            <p>
                ${data.Locations.join(", ")}
            </p>


            <br>


            <h3>👥 Associated People</h3>

            <p>
                ${data.Associated_People.join(", ")}
            </p>


            <br>


            <button
                onclick="openPersonNetwork('${data.Person}')">

                🕸 View Network

            </button>

        `;
    }


    // ========================================================
    // CASE
    // ========================================================

    else if (data.Case_ID) {

        leftBox.innerHTML = `

            <div class="profile-icon">📁</div>

            <h2>${data.Case_ID}</h2>

            <p>
                CASE INVESTIGATION
            </p>

        `;


        rightBox.innerHTML = `

            <h2>Case Information</h2>

            <hr>


            <p>
                <b>Crime Type:</b>
                ${data.Crime_Type.join(", ")}
            </p>


            <p>
                <b>Date:</b>
                ${data.Date.join(", ")}
            </p>


            <p>
                <b>People:</b>
                ${data.People.join(", ")}
            </p>


            <p>
                <b>Phones:</b>
                ${data.Phones.join(", ")}
            </p>


            <p>
                <b>Vehicles:</b>
                ${data.Vehicles.join(", ")}
            </p>


            <p>
                <b>Locations:</b>
                ${data.Locations.join(", ")}
            </p>


            <p>
                <b>Associated People:</b>
                ${data.Associated_People.join(", ")}
            </p>

        `;
    }


    // ========================================================
    // PHONE
    // ========================================================

    else if (data.Phone) {

        leftBox.innerHTML = `

            <div class="profile-icon">📱</div>

            <h2>${data.Phone}</h2>

            <p>
                PHONE INVESTIGATION
            </p>

        `;


        rightBox.innerHTML = `

            <h2>Phone Information</h2>

            <hr>


            <p>
                <b>People:</b>
                ${data.People.join(", ")}
            </p>


            <p>
                <b>Vehicles:</b>
                ${data.Vehicles.join(", ")}
            </p>


            <p>
                <b>Cases:</b>
                ${data.Cases.join(", ")}
            </p>


            <p>
                <b>Locations:</b>
                ${data.Locations.join(", ")}
            </p>


            <p>
                <b>Associated People:</b>
                ${data.Associated_People.join(", ")}
            </p>

        `;
    }


    // ========================================================
    // VEHICLE
    // ========================================================

    else if (data.Vehicle) {

        leftBox.innerHTML = `

            <div class="profile-icon">🚗</div>

            <h2>${data.Vehicle}</h2>

            <p>
                VEHICLE INVESTIGATION
            </p>

        `;


        rightBox.innerHTML = `

            <h2>Vehicle Information</h2>

            <hr>


            <p>
                <b>People:</b>
                ${data.People.join(", ")}
            </p>


            <p>
                <b>Phones:</b>
                ${data.Phones.join(", ")}
            </p>


            <p>
                <b>Cases:</b>
                ${data.Cases.join(", ")}
            </p>


            <p>
                <b>Locations:</b>
                ${data.Locations.join(", ")}
            </p>


            <p>
                <b>Associated People:</b>
                ${data.Associated_People.join(", ")}
            </p>

        `;
    }


    // ========================================================
    // LOCATION
    // ========================================================

    else if (data.Location) {

        leftBox.innerHTML = `

            <div class="profile-icon">📍</div>

            <h2>${data.Location}</h2>

            <p>
                LOCATION INVESTIGATION
            </p>

        `;


        rightBox.innerHTML = `

            <h2>Location Information</h2>

            <hr>


            <p>
                <b>People:</b>
                ${data.People.join(", ")}
            </p>


            <p>
                <b>Phones:</b>
                ${data.Phones.join(", ")}
            </p>


            <p>
                <b>Vehicles:</b>
                ${data.Vehicles.join(", ")}
            </p>


            <p>
                <b>Cases:</b>
                ${data.Cases.join(", ")}
            </p>


            <p>
                <b>Associated People:</b>
                ${data.Associated_People.join(", ")}
            </p>

        `;
    }


    // Add both boxes to the page

    profile.appendChild(leftBox);

    profile.appendChild(rightBox);
}



// ============================================================
// 3. OPEN PERSON NETWORK
// ============================================================

function openPersonNetwork(personName) {

    window.location.href =
        `network.html?person=${encodeURIComponent(personName)}`;

}



// ============================================================
// 4. LOAD PERSON NETWORK FROM FLASK
// ============================================================

async function loadPersonNetwork(personName) {

    try {

        const response = await fetch(
            `/network/person/${encodeURIComponent(personName)}`
        );

        const data = await response.json();


        // ================================================
        // CHECK FOR BACKEND ERROR
        // ================================================

        if (!response.ok) {

            alert(data.error);
            return;
        }


        // ================================================
        // NETWORK TITLE
        // ================================================

        document.getElementById("networkTitle").textContent =
            `${data.person}'s Network`;


        document.getElementById("networkDescription").textContent =
            `Network relationships for ${data.person}.`;


        // ================================================
        // NETWORK STATISTICS
        // ================================================

        document.getElementById("investigatedPerson").textContent =
            data.person;


        document.getElementById("nodeCount").textContent =
            data.nodes.length;


        document.getElementById("edgeCount").textContent =
            data.edges.length;


        // ================================================
        // NETWORK RISK ANALYSIS
        // ================================================

        if (data.analysis) {

            document.getElementById("riskDegree").textContent =
                data.analysis.degree;


            document.getElementById("riskConnections").textContent =
                data.analysis.connected_people;


            document.getElementById("riskNetworkSize").textContent =
                data.analysis.network_size;


            document.getElementById("riskCommunity").textContent =
                data.analysis.community;


            document.getElementById("riskScore").textContent =
                data.analysis.risk_score;


            document.getElementById("riskLevel").textContent =
                data.analysis.risk_level;


            // ============================================
            // AI / ML ANALYSIS
            // ============================================

            if (data.analysis.ai_analysis) {

    const ai =
        data.analysis.ai_analysis;

    document.getElementById("aiModel").textContent =
        ai.ml_model;

    document.getElementById("aiScore").textContent =
        ai.ai_anomaly_score;

    document.getElementById("aiAssessment").textContent =
        ai.ai_assessment;

    document.getElementById("aiNeighborDegree").textContent =
        ai.features.average_neighbor_degree;

    document.getElementById("aiClustering").textContent =
        ai.features.clustering;


    // ========================================================
    // DATA SOURCES
    // ========================================================

    const sources =
        ai.data_sources || [];

    const sourceElement =
        document.getElementById("aiDataSources");

    if (sourceElement) {

        sourceElement.innerHTML =
            sources
                .map(
                    source =>
                        `<span class="entity-tag">${source}</span>`
                )
                .join("");

    }

}   

        }


        // ================================================
        // DRAW NETWORK
        // ================================================

        drawNetwork(data);


    } catch (error) {

        console.error(error);

        alert(
            "Could not connect to the ZYPHORA backend."
        );

    }

}

// ============================================================
// 5. DRAW NETWORK
// ============================================================

function drawNetwork(data) {

    const container =
        document.getElementById("networkContainer");


    // If we're not on the network page, stop

    if (!container) {
        return;
    }


    // Clear old network

    container.innerHTML = "";


    const nodes = data.nodes;

    const edges = data.edges;

    // ========================================================
// COMMUNITY COLORS
// ========================================================

const communityColors = {

    1: "#2563eb",
    2: "#7c3aed",
    3: "#059669",
    4: "#d97706",
    5: "#dc2626",
    6: "#0891b2",
    7: "#db2777",
    8: "#65a30d",
    9: "#9333ea",
    10: "#ea580c"

};


// ========================================================
// CREATE COMMUNITY LEGEND
// ========================================================

const legend =
    document.getElementById("networkLegend");


if (legend) {

    legend.innerHTML = `
        <h2>Network Legend</h2>

        <p>
            ⚪ Investigated Person
        </p>
    `;


    const communities = [
        ...new Set(
            nodes.map(
                node => node.community
            )
        )
    ];


    communities.sort(
        (a, b) => a - b
    );


    communities.forEach(
        communityId => {

            const color =
                communityColors[communityId]
                || "#475569";


            const item =
                document.createElement("p");


            item.innerHTML = `

                <span
                    style="
                        display:inline-block;
                        width:14px;
                        height:14px;
                        border-radius:50%;
                        background:${color};
                        margin-right:8px;
                    ">
                </span>

                Community ${communityId}

            `;


            legend.appendChild(item);

        }
    );


    const sizeInfo =
        document.createElement("p");


    sizeInfo.innerHTML = `
        <b>Node Size:</b>
        Higher size = higher number of connections
    `;


    legend.appendChild(sizeInfo);

}

    const width =
        container.clientWidth;


    const height =
        container.clientHeight;


    // Create SVG

    const svg =
        document.createElementNS(
            "http://www.w3.org/2000/svg",
            "svg"
        );


    svg.setAttribute(
        "width",
        width
    );


    svg.setAttribute(
        "height",
        height
    );


    container.appendChild(svg);


    // Store node positions

    const positions = {};


    // ========================================================
    // POSITION NODES
    // ========================================================

    nodes.forEach((node, index) => {

        const angle =
            (2 * Math.PI * index) /
            nodes.length;


        // Smaller radius keeps nodes
        // inside the network box

        const radius =
            Math.min(width, height) * 0.25;


        positions[node.id] = {

            x:
                width / 2 +
                Math.cos(angle) * radius,

            y:
                height / 2 +
                Math.sin(angle) * radius

        };

    });


    // ========================================================
    // PUT INVESTIGATED PERSON IN CENTER
    // ========================================================

    positions[data.person] = {

        x: width / 2,

        y: height / 2

    };


    // ========================================================
    // DRAW EDGES
    // ========================================================

    edges.forEach(edge => {

        const source =
            positions[edge.source];


        const target =
            positions[edge.target];


        if (!source || !target) {
            return;
        }


        const line =
            document.createElementNS(
                "http://www.w3.org/2000/svg",
                "line"
            );


        line.setAttribute(
            "x1",
            source.x
        );


        line.setAttribute(
            "y1",
            source.y
        );


        line.setAttribute(
            "x2",
            target.x
        );


        line.setAttribute(
            "y2",
            target.y
        );


        line.setAttribute(
            "stroke",
            "#3b82f6"
        );


        line.setAttribute(
            "stroke-width",
            "2"
        );


        line.setAttribute(
            "opacity",
            "0.5"
        );


        svg.appendChild(line);

    });


    // ========================================================
    // DRAW NODES
    // ========================================================

    nodes.forEach(node => {

        const position =
            positions[node.id];


        // Create circle

        const circle =
            document.createElementNS(
                "http://www.w3.org/2000/svg",
                "circle"
            );


        // Higher degree = larger node

        const size =
            12 + node.degree * 2;


        circle.setAttribute(
            "cx",
            position.x
        );


        circle.setAttribute(
            "cy",
            position.y
        );


        circle.setAttribute(
            "r",
            size
        );


        // Highlight investigated person

if (node.id === data.person) {

    // Investigated person gets a special highlight

    circle.setAttribute(
        "fill",
        "#ffffff"
    );

    circle.setAttribute(
        "stroke",
        "#2563eb"
    );

    circle.setAttribute(
        "stroke-width",
        "4"
    );

} else {

    circle.setAttribute(
        "fill",
        communityColors[node.community]
        || "#475569"
    );

}

        circle.setAttribute(
            "stroke",
            "#60a5fa"
        );


        circle.setAttribute(
            "stroke-width",
            "2"
        );


        svg.appendChild(circle);


        // ====================================================
        // NODE LABEL
        // ====================================================

        const text =
            document.createElementNS(
                "http://www.w3.org/2000/svg",
                "text"
            );


        text.setAttribute(
            "x",
            position.x
        );


        text.setAttribute(
            "y",
            position.y + size + 16
        );


        text.setAttribute(
            "text-anchor",
            "middle"
        );


        text.setAttribute(
            "fill",
            "white"
        );


        text.setAttribute(
            "font-size",
            "12"
        );


        text.textContent =
            node.id;


        svg.appendChild(text);

    });

}

async function loadDashboard() {

    try {

        const response =
            await fetch("/dashboard");

        const data =
            await response.json();

        if (!response.ok) {

            console.error(data);
            return;
        }

        document.getElementById("totalCases").textContent =
            data.total_cases;

        document.getElementById("criminalProfiles").textContent =
            data.criminal_profiles;

        document.getElementById("networksDetected").textContent =
            data.networks_detected;

        document.getElementById("highRisk").textContent =
            data.high_risk;

    } catch (error) {

        console.error(
            "Dashboard error:",
            error
        );

    }
}

if (
    document.getElementById("totalCases")
) {

    loadDashboard();

}