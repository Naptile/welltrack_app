
const sleepLabels = JSON.parse(document.getElementById('sleep-dates').textContent);
const sleepDataValues = JSON.parse(document.getElementById('sleep-hours').textContent);

const waterLabels = JSON.parse(document.getElementById('water-dates').textContent);
const waterDataValues = JSON.parse(document.getElementById('water-liters').textContent);

const activityLabels = JSON.parse(document.getElementById('activity-dates').textContent);
const activityDataValues = JSON.parse(document.getElementById('activity-minutes').textContent);

function createBarChart(canvasId, labels, data, color) {
    return new Chart(
        document.getElementById(canvasId),
        {
            type: 'bar',
            data: { labels: labels, datasets: [{ label: '', data: data, backgroundColor: color, borderColor: color, borderWidth: 1, borderRadius: 5 }] },
            options: { responsive: true, plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true } } }
        }
    );
}

createBarChart('sleepChart', sleepLabels, sleepDataValues, 'rgba(13, 110, 253, 0.6)');
createBarChart('waterChart', waterLabels, waterDataValues, 'rgba(40, 167, 69, 0.6)');
createBarChart('activityChart', activityLabels, activityDataValues, 'rgba(255, 193, 7, 0.6)');

