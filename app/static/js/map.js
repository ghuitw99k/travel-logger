// 初始化地圖
function initMap(tripId) {
    // 預設台北中心點
    const map = L.map('map').setView([25.033, 121.565], 13);
    
    // 使用 OpenStreetMap 圖磚
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        maxZoom: 19,
        attribution: '© OpenStreetMap contributors'
    }).addTo(map);
    
    // 載入景點資料
    fetch(`/places/trip/${tripId}/map-data`)
        .then(res => res.json())
        .then(places => {
            if (places.length === 0) {
                return;
            }
            
            const markers = [];
            const latlngs = [];
            
            // 為每個景點建立標記
            places.forEach((place, index) => {
                const lat = place.lat;
                const lng = place.lng;
                latlngs.push([lat, lng]);
                
                // 根據類別選擇標記顏色
                let markerColor = 'blue';
                if (place.category === '美食') markerColor = 'red';
                else if (place.category === '景觀') markerColor = 'green';
                else if (place.category === '住宿') markerColor = 'orange';
                
                // 建立標記
                const marker = L.marker([lat, lng])
                    .bindPopup(`
                        <div style="min-width: 150px;">
                            <strong>${place.name}</strong><br>
                            ${place.category ? `🏷️ ${place.category}<br>` : ''}
                            ${place.rating ? `⭐ ${place.rating}/5<br>` : ''}
                            <small class="text-muted">#${index + 1}</small>
                        </div>
                    `)
                    .addTo(map);
                
                markers.push(marker);
            });
            
            // 繪製路線
            if (latlngs.length > 1) {
                const polyline = L.polyline(latlngs, {
                    color: '#007bff',
                    weight: 3,
                    opacity: 0.7,
                    dashArray: '10, 5'
                }).addTo(map);
                
                // 加上箭頭（簡化版）
                latlngs.forEach((latlng, i) => {
                    if (i > 0) {
                        const prevLatLng = latlngs[i - 1];
                        const midLat = (latlng[0] + prevLatLng[0]) / 2;
                        const midLng = (latlng[1] + prevLatLng[1]) / 2;
                        
                        L.circleMarker([midLat, midLng], {
                            radius: 3,
                            color: '#007bff',
                            fillColor: '#007bff',
                            fillOpacity: 1
                        }).addTo(map);
                    }
                });
                
                // 調整地圖視野以包含所有標記
                map.fitBounds(polyline.getBounds(), { padding: [50, 50] });
            } else if (latlngs.length === 1) {
                map.setView(latlngs[0], 15);
            }
            
            // 加入圖例
            const legend = L.control({ position: 'bottomright' });
            legend.onAdd = function() {
                const div = L.DomUtil.create('div', 'info legend');
                div.innerHTML = `
                    <div style="background: white; padding: 10px; border-radius: 5px; box-shadow: 0 2px 4px rgba(0,0,0,0.2);">
                        <strong>圖例</strong><br>
                        📍 景點 (${places.length})<br>
                        <span style="color: #007bff;">━━</span> 路線<br>
                    </div>
                `;
                return div;
            };
            legend.addTo(map);
        })
        .catch(err => {
            console.error('無法載入地圖資料:', err);
        });
}

// 取得當前位置（用於新增景點時自動填入座標）
function getCurrentLocation() {
    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(
            position => {
                document.getElementById('latitude').value = position.coords.latitude.toFixed(8);
                document.getElementById('longitude').value = position.coords.longitude.toFixed(8);
            },
            error => {
                alert('無法取得位置資訊');
            }
        );
    } else {
        alert('瀏覽器不支援定位功能');
    }
}
