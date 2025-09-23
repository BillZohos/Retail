// main.js
// Render the running total sales line graph using Chart.js

document.addEventListener('DOMContentLoaded', function () {
  const ctx = document.getElementById('salesChart').getContext('2d');
  const labels = runningSalesData.map(item => item.date);
  const data = runningSalesData.map(item => item.runningTotal);

  new Chart(ctx, {
    type: 'line',
    data: {
      labels: labels,
      datasets: [{
        label: 'Running Total Sales',
        data: data,
        borderColor: '#007bff',
        backgroundColor: 'rgba(0, 123, 255, 0.1)',
        fill: true,
        tension: 0.2,
        pointRadius: 2
      }]
    },
    options: {
      responsive: true,
      plugins: {
        legend: { display: true },
        title: {
          display: false
        }
      },
      scales: {
        x: {
          title: { display: true, text: 'Date' },
          ticks: { autoSkip: true, maxTicksLimit: 15 }
        },
        y: {
          title: { display: true, text: 'Running Total Sales' },
          beginAtZero: true
        }
      }
    }
  });
});
