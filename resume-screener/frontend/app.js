const API_BASE = '/api';

let state = {
    roles: [],
    candidates: [],
    selectedRole: null,
    selectedCandidate: null,
    assessmentResults: null,
    systemReady: true
};

// DOM Elements
const rolesList = document.getElementById('roles-list');
const candidatesGrid = document.getElementById('candidates-grid');
const scorecardView = document.getElementById('scorecard-view');
const runAnalysisBtn = document.getElementById('run-analysis-btn');
const currentViewTitle = document.getElementById('current-view-title');
const currentViewSubtitle = document.getElementById('current-view-subtitle');
const candCountBadge = document.getElementById('cand-count');
const apiStatus = document.getElementById('api-status');

// Overlay Elements
const loadingOverlay = document.getElementById('loading-overlay');
const loadingFill = document.getElementById('loading-fill');

async function init() {
    apiStatus.textContent = 'System Ready';
    await fetchRoles();
    await fetchCandidates();
}

async function fetchRoles() {
    try {
        const res = await fetch(`${API_BASE}/roles`);
        if(res.ok) state.roles = await res.json();
        renderRoles();
    } catch (e) { console.error('Roles fetch failed', e); }
}

async function fetchCandidates() {
    try {
        const res = await fetch(`${API_BASE}/candidates`);
        if(res.ok) state.candidates = await res.json();
        candCountBadge.textContent = state.candidates.length;
        renderCandidates();
    } catch (e) { console.error('Cands fetch failed', e); }
}

function renderRoles() {
    rolesList.innerHTML = '';
    state.roles.forEach(role => {
        const li = document.createElement('li');
        li.className = 'nav-item';
        li.innerHTML = `<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="7" width="20" height="14" rx="2" ry="2"></rect><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"></path></svg> ${role.title}`;
        
        li.onclick = () => {
            document.querySelectorAll('.nav-item').forEach(el => el.classList.remove('active'));
            li.classList.add('active');
            selectRole(role);
        };
        rolesList.appendChild(li);
    });
}

function selectRole(role) {
    state.selectedRole = role;
    currentViewTitle.textContent = role.title;
    
    if (state.assessmentResults && state.assessmentResults[role.id]) {
        currentViewSubtitle.textContent = "Showing AI Assessment Results categorized by Match Score";
    } else {
        currentViewSubtitle.textContent = "Click 'Assess All Candidates' to run the AI matching engine.";
    }
    
    state.selectedCandidate = null;
    scorecardView.style.display = 'none';
    renderCandidates();
}

function renderCandidates() {
    candidatesGrid.innerHTML = '';
    
    let displayCands = [...state.candidates];
    if (state.selectedRole && state.assessmentResults && state.assessmentResults[state.selectedRole.id]) {
        displayCands.sort((a, b) => {
            const scoreA = state.assessmentResults[state.selectedRole.id][a.id].overall_match;
            const scoreB = state.assessmentResults[state.selectedRole.id][b.id].overall_match;
            return scoreB - scoreA;
        });
    }

    displayCands.forEach(cand => {
        const card = document.createElement('div');
        card.className = `cand-card ${state.selectedCandidate?.id === cand.id ? 'selected' : ''}`;
        
        let scoreHtml = '';
        if (state.selectedRole && state.assessmentResults && state.assessmentResults[state.selectedRole.id]) {
            const result = state.assessmentResults[state.selectedRole.id][cand.id];
            let scoreClass = 'score-med';
            if (result.overall_match >= 85) scoreClass = 'score-high';
            if (result.overall_match < 70) scoreClass = 'score-low';
            
            scoreHtml = `<div class="mini-score ${scoreClass}">${result.overall_match}%</div>`;
        }

        card.innerHTML = `
            <div class="cand-info-sm">
                <h4>${cand.name}</h4>
                <p>ID: ${cand.id}</p>
            </div>
            ${scoreHtml}
        `;
        
        card.onclick = () => {
            if (!state.selectedRole) {
                alert("Please select a role from the sidebar first.");
                return;
            }
            if (!state.assessmentResults) {
                alert("Assess candidates first by clicking 'Assess All Candidates'");
                return;
            }
            state.selectedCandidate = cand;
            renderCandidates(); 
            renderScorecard();
        };
        
        candidatesGrid.appendChild(card);
    });
}

function renderScorecard() {
    if (!state.selectedCandidate || !state.selectedRole || !state.assessmentResults) return;
    
    const result = state.assessmentResults[state.selectedRole.id][state.selectedCandidate.id];
    scorecardView.style.display = 'flex';
    
    document.getElementById('sc-name').textContent = state.selectedCandidate.name;
    document.getElementById('sc-role').textContent = `Assessed for: ${state.selectedRole.title}`;
    
    const circle = document.getElementById('overall-match-circle');
    const scOverall = document.getElementById('sc-overall');
    
    circle.style.strokeDasharray = `0, 100`;
    scOverall.textContent = '0%';
    
    if(result.overall_match >= 85) circle.style.stroke = 'var(--accent-green)';
    else if (result.overall_match >= 70) circle.style.stroke = 'var(--accent-warning)';
    else circle.style.stroke = 'var(--accent-danger)';

    setTimeout(() => {
        circle.style.strokeDasharray = `${result.overall_match}, 100`;
        scOverall.textContent = `${result.overall_match}%`;
    }, 100);

    const recBanner = document.getElementById('sc-rec');
    recBanner.textContent = `AI Decision: ${result.recommendation}`;
    recBanner.className = 'recommendation-banner';
    if(result.overall_match < 70) recBanner.classList.add('pass');
    else if(result.overall_match < 85) recBanner.classList.add('warn');
    
    const metrics = result.metrics;
    document.getElementById('m-tech-score').textContent = `${metrics.technical_skills.score}/100`;
    document.getElementById('m-tech-reason').textContent = metrics.technical_skills.reasoning;
    setTimeout(() => { document.getElementById('m-tech-fill').style.width = `${metrics.technical_skills.score}%`; }, 200);

    document.getElementById('m-exp-score').textContent = `${metrics.experience.score}/100`;
    document.getElementById('m-exp-reason').textContent = metrics.experience.reasoning;
    setTimeout(() => { document.getElementById('m-exp-fill').style.width = `${metrics.experience.score}%`; }, 300);

    document.getElementById('m-dom-score').textContent = `${metrics.cultural_domain_fit.score}/100`;
    document.getElementById('m-dom-reason').textContent = metrics.cultural_domain_fit.reasoning;
    setTimeout(() => { document.getElementById('m-dom-fill').style.width = `${metrics.cultural_domain_fit.score}%`; }, 400);

    document.getElementById('sc-summary').textContent = result.summary_feedback;
}

runAnalysisBtn.addEventListener('click', async () => {
    runAnalysisBtn.disabled = true;
    loadingOverlay.style.display = 'flex';
    
    let progress = 0;
    const interval = setInterval(() => {
        progress += Math.random() * 15;
        if (progress > 95) progress = 95;
        loadingFill.style.width = `${progress}%`;
    }, 500);

    try {
        const res = await fetch(`${API_BASE}/assess_all`, {
            method: 'POST'
        });
        
        if(!res.ok) {
            const errorData = await res.json().catch(() => ({}));
            throw new Error(errorData.detail || "API Execution Failed");
        }
        
        state.assessmentResults = await res.json();
        
        clearInterval(interval);
        loadingFill.style.width = `100%`;
        
        setTimeout(() => {
            loadingOverlay.style.display = 'none';
            runAnalysisBtn.disabled = false;
            runAnalysisBtn.innerHTML = `<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg> Assessment Complete`;
            runAnalysisBtn.style.background = 'var(--accent-green)';
            if(state.selectedRole) renderCandidates();
        }, 800);
        
    } catch (e) {
        clearInterval(interval);
        loadingOverlay.style.display = 'none';
        runAnalysisBtn.disabled = false;
        alert(`Analysis failed: ${e.message}\nMake sure your Gemini API limits are not exceeded.`);
        console.error(e);
    }
});

// Modal Logic
document.getElementById('open-add-role-btn').addEventListener('click', () => {
    document.getElementById('new-role-title').value = '';
    document.getElementById('new-role-desc').value = '';
    document.getElementById('role-modal').style.display = 'flex';
});

document.getElementById('open-add-cand-btn').addEventListener('click', () => {
    document.getElementById('new-cand-name').value = '';
    document.getElementById('new-cand-text').value = '';
    document.getElementById('cand-modal').style.display = 'flex';
});

document.getElementById('submit-role-btn').addEventListener('click', async () => {
    const title = document.getElementById('new-role-title').value.trim();
    const desc = document.getElementById('new-role-desc').value.trim();
    if(!title || !desc) {
        alert("Please fill in both fields");
        return;
    }
    
    const newRole = {
        id: `role_${Date.now()}`,
        title: title,
        description: desc
    };
    
    await fetch(`${API_BASE}/roles`, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(newRole)
    });
    
    document.getElementById('role-modal').style.display = 'none';
    state.assessmentResults = null; 
    await fetchRoles();
    
    if(state.selectedRole) {
        state.selectedCandidate = null;
        scorecardView.style.display = 'none';
        currentViewSubtitle.textContent = "New role added. Please Assess All Candidates again.";
    }
});

document.getElementById('submit-cand-btn').addEventListener('click', async () => {
    const name = document.getElementById('new-cand-name').value.trim();
    const text = document.getElementById('new-cand-text').value.trim();
    if(!name || !text) {
        alert("Please fill in both fields");
        return;
    }
    
    const newCand = {
        id: `cand_${Date.now()}`,
        name: name,
        text: text
    };
    
    await fetch(`${API_BASE}/candidates`, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(newCand)
    });
    
    document.getElementById('cand-modal').style.display = 'none';
    state.assessmentResults = null;
    await fetchCandidates();
    
    if(state.selectedRole) {
        state.selectedCandidate = null;
        scorecardView.style.display = 'none';
        currentViewSubtitle.textContent = "New candidate added. Please Assess All Candidates again.";
    }
});

init();
