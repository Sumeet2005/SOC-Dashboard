class SOCDashboard {
    constructor() {
        this.chart = null;
        this.init();
        this.startRealTimeUpdates();
    }

    async init() {
        await this.loadMetrics();
        await this.loadWorkflowStatus();
        await this.loadRecentAlerts();
        this.initChart();
    }

    async loadMetrics() {
        try {
            const response = await fetch('/api/metrics');
            const data = await response.json();
            
            document.getElementById('totalAlerts').textContent = data.total_alerts;
            document.getElementById('resolvedAlerts').textContent = data.resolved_alerts;
            document.getElementById('pendingAlerts').textContent = data.pending_alerts;
            document.getElementById('responseTime').textContent = `${data.mean_response_time}min`;
            document.getElementById('lastUpdated').textContent = new Date(data.timestamp).toLocaleString();
            
        } catch (error) {
            console.error('Error loading metrics:', error);
        }
    }

    async loadWorkflowStatus() {
        try {
            const response = await fetch('/api/workflows/status');
            const data = await response.json();
            
            const workflowList = document.getElementById('workflowList');
            workflowList.innerHTML = data.workflows.map(workflow => `
                <div class="workflow-item">
                    <div>
                        <strong>${workflow.name}</strong><br>
                        <small>Success Rate: ${workflow.success_rate}%</small>
                    </div>
                    <span class="status-badge status-${workflow.status}">${workflow.status}</span>
                </div>
            `).join('');
            
        } catch (error) {
            console.error('Error loading workflow status:', error);
        }
    }

    async loadRecentAlerts() {
        try {
            const response = await fetch('/api/alerts/recent');
            const data = await response.json();
            
            const alertsList = document.getElementById('alertsList');
            alertsList.innerHTML = data.recent_alerts.map(alert => `
                <div class="alert-item severity-${alert.severity.toLowerCase()}">
                    <div>
                        <strong>${alert.type}</strong><br>
                        <small>ID: ${alert.id}</small>
                    </div>
                    <span class="severity-${alert.severity.toLowerCase()}">${alert.severity}</span>
                    <span>${alert.status}</span>
                    <span>${alert.agent}</span>
                </div>
            `).join('');
            
        } catch (error) {
            console.error('Error loading recent alerts:', error);
        }
    }

    initChart() {
        const ctx = document.getElementById('detectionChart').getContext('2d');
        this.chart = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Detected', 'Missed'],
                datasets: [{
                    data: [95, 5],
                    backgroundColor: ['#28a745', '#dc3545'],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }

    startRealTimeUpdates() {
        // Update every 30 seconds
        setInterval(() => {
            this.loadMetrics();
            this.loadWorkflowStatus();
            this.loadRecentAlerts();
        }, 30000);
    }
}

// Initialize dashboard when page loads
document.addEventListener('DOMContentLoaded', () => {
    new SOCDashboard();
});
