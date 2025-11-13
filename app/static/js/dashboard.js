let dashboardData = { bookings: [], rooms: [], users: [] };
    let bookingsChart, revenueChart, statusPieChart, roomTypePieChart;

  
    // Charts Create Functions
    function groupByPeriod(bookings, period) {
      const grouped = {};
      bookings.forEach(b => {
        if (!b.checkin) return;
        const date = new Date(b.checkin);
        let key, sortKey;
        switch (period) {
          case "daily":
            key = date.toLocaleDateString("en-GB");
            sortKey = date.getTime();
            break;
          case "weekly":
            const week = Math.ceil(date.getDate()/7);
            key = `${date.toLocaleString("default",{month:"short"})} W${week}`;
            sortKey = date.getFullYear()*1000 + date.getMonth()*10 + week;
            break;
          case "monthly":
          default:
            key = date.toLocaleString("default",{month:"short", year:"numeric"});
            sortKey = date.getFullYear()*100 + date.getMonth();
        }
        if(!grouped[key]) grouped[key] = { count:0, revenue:0, sortKey };
        grouped[key].count +=1;
        grouped[key].revenue += b.total || 0;
      });
      return grouped;
    }

    function createBookingsChart() {
      const ctx = document.getElementById('bookingsChart').getContext('2d');
      bookingsChart = new Chart(ctx, {
        type:'line',
        data:{ labels:[], datasets:[{ label:'Bookings', data:[], borderColor:'rgb(59,130,246)', backgroundColor:'rgba(59,130,246,0.1)', tension:0.1 }] },
        options:{ responsive:true, scales:{ y:{ beginAtZero:true, ticks:{ stepSize:1, callback:v=>Number.isInteger(v)?v:null }}}}
      });
    }

    function createRevenueChart() {
      const ctx = document.getElementById('revenueChart').getContext('2d');
      revenueChart = new Chart(ctx,{
        type:'line',
        data:{ labels:[], datasets:[{ label:'Revenue', data:[], borderColor:'rgb(16,185,129)', backgroundColor:'rgba(16,185,129,0.1)', tension:0.1 }] },
        options:{ responsive:true }
      });
    }

    function createStatusPieChart() {
      const ctx = document.getElementById('statusPieChart').getContext('2d');
      statusPieChart = new Chart(ctx,{
        type:'pie',
        data:{ labels:[], datasets:[{ data:[], backgroundColor:['#3B82F6','#10B981','#F59E0B','#EF4444','#e6299aff'] }]},
        options:{ responsive:false }
      });
    }

    function createRoomTypePieChart() {
      const ctx = document.getElementById('roomTypePieChart').getContext('2d');
      roomTypePieChart = new Chart(ctx,{
        type:'pie',
        data:{ labels:[], datasets:[{ data:[], backgroundColor:['#6366F1','#EC4899','#F59E0B','#10B981'] }]},
        options:{ responsive:false }
      });
    }

    // Charts Update Functions
    function updateCounters() {
      const b = dashboardData.bookings || [];
      const u = dashboardData.users || [];
      document.getElementById("totalBookings").textContent = b.length;
      document.getElementById("totalUsers").textContent = u.length;
      document.getElementById("totalRevenue").textContent = "₹" + b.reduce((sum,x)=>sum+(x.total||0),0).toLocaleString();
      document.getElementById("ongoingBookings").textContent = b.filter(x=>x.status=="Ongoing").length;
      document.getElementById("cancelledBookings").textContent = b.filter(x=>x.status=="Cancelled").length;
    }

    function updateBookingsChart(filter){
      const grouped = groupByPeriod(dashboardData.bookings, filter);
      bookingsChart.data.labels = Object.keys(grouped).sort((a,b)=>grouped[a].sortKey-grouped[b].sortKey);
      bookingsChart.data.datasets[0].data = Object.values(grouped).map(v=>v.count);
      bookingsChart.update();
    }

    function updateRevenueChart(filter){
      const grouped = groupByPeriod(dashboardData.bookings, filter);
      revenueChart.data.labels = Object.keys(grouped).sort((a,b)=>grouped[a].sortKey-grouped[b].sortKey);
      revenueChart.data.datasets[0].data = Object.values(grouped).map(v=>v.revenue);
      revenueChart.update();
    }

    function updateStatusPieChart(){
      const counts = dashboardData.bookings.reduce((acc,b)=>{ acc[b.status]=(acc[b.status]||0)+1; return acc; },{});
      statusPieChart.data.labels = Object.keys(counts);
      statusPieChart.data.datasets[0].data = Object.values(counts);
      statusPieChart.update();
    }

    function updateRoomTypePieChart(){
      const rooms = dashboardData.rooms.reduce((acc,r)=>{ acc[r.id]=r.type; return acc; },{});
      const counts = {};
      dashboardData.bookings.forEach(b=>{
        (b.selectedRooms||[]).forEach(rid=>{
          const t = rooms[rid]||"Unknown";
          counts[t]=(counts[t]||0)+1;
        });
      });
      roomTypePieChart.data.labels = Object.keys(counts);
      roomTypePieChart.data.datasets[0].data = Object.values(counts);
      roomTypePieChart.update();
    }

    function updateRecentBookingsTable(){
      const t = document.getElementById('recentBookingsTable');
      const bookings = (dashboardData.bookings||[]).sort((a,b)=>new Date(b.checkin)-new Date(a.checkin)).slice(0,5);
      t.innerHTML = bookings.map(b=>{
        const statusClass = {'Completed':'text-green-800','Ongoing':'text-amber-800','Upcoming':'text-blue-800','Cancelled':'text-red-800','Rescheduled':'text-gray-800'};
        return `<tr>
          <td class="px-4 py-3 text-sm font-medium text-gray-900">${b.id}</td>
          <td class="px-4 py-3 text-sm text-gray-500">${b.user}</td>
          <td class="px-4 py-3 text-sm text-gray-500">${b.selectedRooms}</td>
          <td class="px-4 py-3 text-sm text-gray-500">${b.checkin}</td>
          <td class="px-4 py-3"><span class="px-2 py-1 text-xs font-semibold rounded-full ${statusClass[b.status]||'bg-gray-100 text-gray-800'}">${b.status}</span></td>
          <td class="px-4 py-3 text-sm font-medium text-gray-900">₹${b.total}</td>
        </tr>`;
      }).join('');
    }

    // WebSocket Connection
    function initWebSocket(){
      const ws = new WebSocket(`ws://${window.location.host}/dashboard/ws/dashboard`);
      ws.onmessage = e=>{
        dashboardData = JSON.parse(e.data);
        updateCounters();
        updateBookingsChart(document.getElementById('bookingsFilter').value);
        updateRevenueChart(document.getElementById('revenueFilter').value);
        updateStatusPieChart();
        updateRoomTypePieChart();
        updateRecentBookingsTable();
      };
      ws.onclose = ()=>setTimeout(initWebSocket,5000); // reconnect if disconnected
    }

    // Init
    document.addEventListener("DOMContentLoaded",()=>{
      createBookingsChart();
      createRevenueChart();
      createStatusPieChart();
      createRoomTypePieChart();

      initWebSocket();

      document.getElementById('bookingsFilter').addEventListener('change',function(){
        updateBookingsChart(this.value);
      });
      document.getElementById('revenueFilter').addEventListener('change',function(){
        updateRevenueChart(this.value);
      });
    });