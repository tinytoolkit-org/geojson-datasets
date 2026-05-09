#!/usr/bin/env python3
import json
import random
import math
import os
from datetime import datetime, timedelta

def main():
    random.seed(20260509)
    
    # 1. World Capitals (200)
    capitals_data = [
        ("Kabul", "Afghanistan", "AFG", 69.1723, 34.5285, 4635000),
        ("Tirana", "Albania", "ALB", 19.8189, 41.3275, 520000),
        ("Algiers", "Algeria", "DZA", 3.0588, 36.7538, 2988000),
        ("Andorra la Vella", "Andorra", "AND", 1.5218, 42.5063, 230000),
        ("Luanda", "Angola", "AGO", 13.2345, -8.8368, 8900000),
        ("Buenos Aires", "Argentina", "ARG", -58.3816, -34.6037, 15330000),
        ("Yerevan", "Armenia", "ARM", 44.5152, 40.1792, 1090000),
        ("Canberra", "Australia", "AUS", 149.1300, -35.2809, 431000),
        ("Vienna", "Austria", "AUT", 16.3738, 48.2082, 1930000),
        ("Baku", "Azerbaijan", "AZE", 49.8671, 40.4093, 2300000),
        ("Nassau", "Bahamas", "BHS", -77.3390, 25.0443, 275000),
        ("Manama", "Bahrain", "BHR", 50.5860, 26.2285, 157000),
        ("Dhaka", "Bangladesh", "BGD", 90.4125, 23.8103, 22478000),
        ("Bridgetown", "Barbados", "BRB", -59.6131, 13.0968, 110000),
        ("Minsk", "Belarus", "BLR", 27.5615, 53.9006, 1996000),
        ("Brussels", "Belgium", "BEL", 4.3517, 50.8503, 1220000),
        ("Belmopan", "Belize", "BLZ", -88.7667, 17.2500, 25000),
        ("Porto-Novo", "Benin", "BEN", 2.6288, 6.4969, 265000),
        ("Thimphu", "Bhutan", "BTN", 89.6393, 27.4728, 115000),
        ("Sucre", "Bolivia", "BOL", -65.2592, -19.0333, 300000),
        ("Sarajevo", "Bosnia and Herzegovina", "BIH", 18.4131, 43.8563, 275000),
        ("Gaborone", "Botswana", "BWA", 25.9231, -24.6282, 231000),
        ("Brasilia", "Brazil", "BRA", -47.8825, -15.7942, 4800000),
        ("Bandar Seri Begawan", "Brunei", "BRN", 114.9404, 4.8903, 100000),
        ("Sofia", "Bulgaria", "BGR", 23.3219, 42.6977, 1240000),
        ("Ouagadougou", "Burkina Faso", "BFA", -1.5333, 12.3500, 2450000),
        ("Gitega", "Burundi", "BDI", 29.9246, -3.4274, 135000),
        ("Praia", "Cabo Verde", "CPV", -23.5133, 14.9177, 159000),
        ("Phnom Penh", "Cambodia", "KHM", 104.9160, 11.5449, 2300000),
        ("Yaounde", "Cameroon", "CMR", 11.5021, 3.8480, 2800000),
        ("Ottawa", "Canada", "CAN", -75.6972, 45.4215, 1000000),
        ("Bangui", "Central African Republic", "CAF", 18.5583, 4.3947, 890000),
        ("N'Djamena", "Chad", "TCD", 15.0444, 12.1348, 1600000),
        ("Santiago", "Chile", "CHL", -70.6693, -33.4489, 6800000),
        ("Beijing", "China", "CHN", 116.4074, 39.9042, 21540000),
        ("Bogota", "Colombia", "COL", -74.0721, 4.7110, 8000000),
        ("Moroni", "Comoros", "COM", 43.2551, -11.7172, 60000),
        ("Brazzaville", "Congo", "COG", 15.2832, -4.2634, 2500000),
        ("San Jose", "Costa Rica", "CRI", -84.0739, 9.9281, 340000),
        ("Zagreb", "Croatia", "HRV", 15.9819, 45.8150, 800000),
        ("Havana", "Cuba", "CUB", -82.3666, 23.1136, 2130000),
        ("Nicosia", "Cyprus", "CYP", 33.3667, 35.1667, 200000),
        ("Prague", "Czechia", "CZE", 14.4378, 50.0755, 1335000),
        ("Kinshasa", "DR Congo", "COD", 15.3070, -4.3224, 15600000),
        ("Copenhagen", "Denmark", "DNK", 12.5683, 55.6761, 800000),
        ("Djibouti", "Djibouti", "DJI", 43.1450, 11.5883, 600000),
        ("Roseau", "Dominica", "DMA", -61.3850, 15.3014, 15000),
        ("Santo Domingo", "Dominican Republic", "DOM", -69.8908, 18.4861, 3300000),
        ("Quito", "Ecuador", "ECU", -78.4678, -0.1807, 2000000),
        ("Cairo", "Egypt", "EGY", 31.2357, 30.0444, 21750000),
        ("San Salvador", "El Salvador", "SLV", -89.2182, 13.6929, 316000),
        ("Malabo", "Equatorial Guinea", "GNQ", 8.7832, 3.7504, 300000),
        ("Asmara", "Eritrea", "ERI", 38.9252, 15.3229, 960000),
        ("Tallinn", "Estonia", "EST", 24.7536, 59.4370, 440000),
        ("Mbabane", "Eswatini", "SWZ", 31.1333, -26.3167, 95000),
        ("Addis Ababa", "Ethiopia", "ETH", 38.7578, 9.0054, 5200000),
        ("Suva", "Fiji", "FJI", 178.4419, -18.1248, 95000),
        ("Helsinki", "Finland", "FIN", 24.9414, 60.1699, 650000),
        ("Paris", "France", "FRA", 2.3522, 48.8566, 2140000),
        ("Libreville", "Gabon", "GAB", 9.4533, 0.3891, 700000),
        ("Banjul", "Gambia", "GMB", -16.5780, 13.4549, 35000),
        ("Tbilisi", "Georgia", "GEO", 44.8271, 41.7151, 1150000),
        ("Berlin", "Germany", "DEU", 13.4050, 52.5200, 3700000),
        ("Accra", "Ghana", "GHA", -0.1870, 5.6037, 2500000),
        ("Athens", "Greece", "GRC", 23.7275, 37.9838, 664000),
        ("St. George's", "Grenada", "GRD", -61.7483, 12.0529, 34000),
        ("Guatemala City", "Guatemala", "GTM", -90.5069, 14.6349, 1200000),
        ("Conakry", "Guinea", "GIN", -13.6773, 9.5370, 2000000),
        ("Bissau", "Guinea-Bissau", "GNB", -15.5833, 11.8500, 500000),
        ("Georgetown", "Guyana", "GUY", -58.1551, 6.8013, 200000),
        ("Port-au-Prince", "Haiti", "HTI", -72.3333, 18.5333, 1000000),
        ("Tegucigalpa", "Honduras", "HND", -87.2068, 14.0723, 1150000),
        ("Budapest", "Hungary", "HUN", 19.0402, 47.4979, 1750000),
        ("Reykjavik", "Iceland", "ISL", -21.8277, 64.1265, 130000),
        ("New Delhi", "India", "IND", 77.2090, 28.6139, 32000000),
        ("Jakarta", "Indonesia", "IDN", 106.8456, -6.2088, 10500000),
        ("Tehran", "Iran", "IRN", 51.3890, 35.6892, 9400000),
        ("Baghdad", "Iraq", "IRQ", 44.3661, 33.3152, 7500000),
        ("Dublin", "Ireland", "IRL", -6.2603, 53.3498, 550000),
        ("Jerusalem", "Israel", "ISR", 35.2137, 31.7683, 930000),
        ("Rome", "Italy", "ITA", 12.4964, 41.9028, 2870000),
        ("Kingston", "Jamaica", "JAM", -76.7936, 17.9714, 670000),
        ("Tokyo", "Japan", "JPN", 139.6917, 35.6895, 13960000),
        ("Amman", "Jordan", "JOR", 35.9284, 31.9454, 4000000),
        ("Astana", "Kazakhstan", "KAZ", 71.4272, 51.1605, 1200000),
        ("Nairobi", "Kenya", "KEN", 36.8219, -1.2921, 4400000),
        ("Tarawa", "Kiribati", "KIR", 172.9717, 1.3278, 65000),
        ("Pyongyang", "Korea (North)", "PRK", 125.7625, 39.0392, 2900000),
        ("Seoul", "Korea (South)", "KOR", 126.9780, 37.5665, 9770000),
        ("Kuwait City", "Kuwait", "KWT", 47.9783, 29.3759, 3000000),
        ("Bishkek", "Kyrgyzstan", "KGZ", 74.5900, 42.8746, 1070000),
        ("Vientiane", "Laos", "LAO", 102.6331, 17.9757, 950000),
        ("Riga", "Latvia", "LVA", 24.1052, 56.9496, 615000),
        ("Beirut", "Lebanon", "LBN", 35.5018, 33.8938, 2400000),
        ("Maseru", "Lesotho", "LSO", 27.4833, -29.3167, 330000),
        ("Monrovia", "Liberia", "LBR", -10.7969, 6.3005, 1500000),
        ("Tripoli", "Libya", "LBY", 13.1913, 32.8872, 1170000),
        ("Vaduz", "Liechtenstein", "LIE", 9.5209, 47.1410, 6000),
        ("Vilnius", "Lithuania", "LTU", 25.2797, 54.6872, 580000),
        ("Luxembourg", "Luxembourg", "LUX", 6.1319, 49.6116, 125000),
        ("Antananarivo", "Madagascar", "MDG", 47.5214, -18.8792, 1300000),
        ("Lilongwe", "Malawi", "MWI", 33.7741, -13.9626, 1100000),
        ("Kuala Lumpur", "Malaysia", "MYS", 101.6869, 3.1390, 1800000),
        ("Male", "Maldives", "MDV", 73.5093, 4.1755, 210000),
        ("Bamako", "Mali", "MLI", -8.0029, 12.6392, 2700000),
        ("Valletta", "Malta", "MLT", 14.5146, 35.8989, 6000),
        ("Majuro", "Marshall Islands", "MHL", 171.3800, 7.0897, 30000),
        ("Nouakchott", "Mauritania", "MRT", -15.9785, 18.0735, 1200000),
        ("Port Louis", "Mauritius", "MUS", 57.5012, -20.1609, 150000),
        ("Mexico City", "Mexico", "MEX", -99.1332, 19.4326, 22000000),
        ("Palikir", "Micronesia", "FSM", 158.1607, 6.9172, 7000),
        ("Chisinau", "Moldova", "MDA", 28.8353, 47.0105, 530000),
        ("Monaco", "Monaco", "MCO", 7.4246, 43.7384, 38000),
        ("Ulaanbaatar", "Mongolia", "MNG", 106.9177, 47.8864, 1500000),
        ("Podgorica", "Montenegro", "MNE", 19.2595, 42.4304, 150000),
        ("Rabat", "Morocco", "MAR", -6.8498, 34.0209, 575000),
        ("Maputo", "Mozambique", "MOZ", 32.5732, -25.9692, 1100000),
        ("Naypyidaw", "Myanmar", "MMR", 96.0785, 19.7633, 1100000),
        ("Windhoek", "Namibia", "NAM", 17.0832, -22.5609, 430000),
        ("Yaren", "Nauru", "NRU", 166.9211, -0.5476, 1100),
        ("Kathmandu", "Nepal", "NPL", 85.3240, 27.7172, 1400000),
        ("Amsterdam", "Netherlands", "NLD", 4.8952, 52.3702, 870000),
        ("Wellington", "New Zealand", "NZL", 174.7762, -41.2865, 415000),
        ("Managua", "Nicaragua", "NIC", -86.2362, 12.1150, 1000000),
        ("Niamey", "Niger", "NER", 2.1098, 13.5116, 1300000),
        ("Abuja", "Nigeria", "NGA", 7.4951, 9.0765, 3500000),
        ("Skopje", "North Macedonia", "MKD", 21.4280, 41.9973, 540000),
        ("Oslo", "Norway", "NOR", 10.7522, 59.9139, 700000),
        ("Muscat", "Oman", "OMN", 58.4059, 23.5859, 1500000),
        ("Islamabad", "Pakistan", "PAK", 73.0479, 33.6844, 1200000),
        ("Ngerulmud", "Palau", "PLW", 134.6242, 7.5004, 300),
        ("Panama City", "Panama", "PAN", -79.5197, 8.9824, 880000),
        ("Port Moresby", "Papua New Guinea", "PNG", 147.1803, -9.4438, 360000),
        ("Asuncion", "Paraguay", "PRY", -57.5759, -25.2637, 520000),
        ("Lima", "Peru", "PER", -77.0428, -12.0464, 11000000),
        ("Manila", "Philippines", "PHL", 120.9842, 14.5995, 14400000),
        ("Warsaw", "Poland", "POL", 21.0122, 52.2297, 1800000),
        ("Lisbon", "Portugal", "PRT", -9.1393, 38.7223, 500000),
        ("Doha", "Qatar", "QAT", 51.5310, 25.2854, 2300000),
        ("Bucharest", "Romania", "ROU", 26.1025, 44.4268, 1800000),
        ("Moscow", "Russia", "RUS", 37.6173, 55.7558, 12600000),
        ("Kigali", "Rwanda", "RWA", 30.0605, -1.9441, 1200000),
        ("Basseterre", "Saint Kitts and Nevis", "KNA", -62.7261, 17.2948, 13000),
        ("Castries", "Saint Lucia", "LCA", -60.9870, 13.9972, 70000),
        ("Kingstown", "Saint Vincent and the Grenadines", "VCT", -61.2248, 13.1584, 13000),
        ("Apia", "Samoa", "WSM", -171.7633, -13.8333, 37000),
        ("San Marino", "San Marino", "SMR", 12.4485, 43.9333, 4000),
        ("Sao Tome", "Sao Tome and Principe", "STP", 6.7273, 0.3302, 72000),
        ("Riyadh", "Saudi Arabia", "SAU", 46.7386, 24.7136, 7500000),
        ("Dakar", "Senegal", "SEN", -17.4467, 14.6928, 3300000),
        ("Belgrade", "Serbia", "SRB", 20.4489, 44.7866, 1200000),
        ("Victoria", "Seychelles", "SYC", 55.4513, -4.6191, 26000),
        ("Freetown", "Sierra Leone", "SLE", -13.2317, 8.4844, 1200000),
        ("Singapore", "Singapore", "SGP", 103.8198, 1.3521, 5600000),
        ("Bratislava", "Slovakia", "SVK", 17.1077, 48.1486, 430000),
        ("Ljubljana", "Slovenia", "SVN", 14.5058, 46.0569, 285000),
        ("Honiara", "Solomon Islands", "SLB", 159.9729, -9.4474, 85000),
        ("Mogadishu", "Somalia", "SOM", 45.3182, 2.0469, 2500000),
        ("Pretoria", "South Africa", "ZAF", 28.1881, -25.7479, 2500000),
        ("Juba", "South Sudan", "SSD", 31.5713, 4.8517, 500000),
        ("Madrid", "Spain", "ESP", -3.7038, 40.4168, 3300000),
        ("Colombo", "Sri Lanka", "LKA", 79.8612, 6.9271, 600000),
        ("Khartoum", "Sudan", "SDN", 32.5599, 15.5007, 6000000),
        ("Paramaribo", "Suriname", "SUR", -55.2038, 5.8664, 240000),
        ("Stockholm", "Sweden", "SWE", 18.0686, 59.3293, 975000),
        ("Bern", "Switzerland", "CHE", 7.4474, 46.9480, 135000),
        ("Damascus", "Syria", "SYR", 36.2765, 33.5138, 2500000),
        ("Taipei", "Taiwan", "TWN", 121.5654, 25.0330, 2600000),
        ("Dushanbe", "Tajikistan", "TJK", 68.7870, 38.5358, 860000),
        ("Dodoma", "Tanzania", "TZA", 35.7516, -6.1722, 410000),
        ("Bangkok", "Thailand", "THA", 100.5018, 13.7563, 10500000),
        ("Dili", "Timor-Leste", "TLS", 125.5736, -8.5568, 220000),
        ("Lome", "Togo", "TGO", 1.2225, 6.1375, 850000),
        ("Nuku'alofa", "Tonga", "TON", -175.2049, -21.1393, 23000),
        ("Port of Spain", "Trinidad and Tobago", "TTO", -61.5180, 10.6549, 37000),
        ("Tunis", "Tunisia", "TUN", 10.1815, 36.8065, 650000),
        ("Ankara", "Turkey", "TUR", 32.8597, 39.9334, 5700000),
        ("Ashgabat", "Turkmenistan", "TKM", 58.3806, 37.9601, 1000000),
        ("Funafuti", "Tuvalu", "TUV", 179.1962, -8.5172, 6000),
        ("Kampala", "Uganda", "UGA", 32.5825, 0.3163, 1680000),
        ("Kyiv", "Ukraine", "UKR", 30.5234, 50.4501, 2900000),
        ("Abu Dhabi", "United Arab Emirates", "ARE", 54.3773, 24.4539, 1500000),
        ("London", "United Kingdom", "GBR", -0.1276, 51.5074, 9000000),
        ("Washington DC", "United States", "USA", -77.0369, 38.9072, 700000),
        ("Montevideo", "Uruguay", "URY", -56.1645, -34.9011, 1380000),
        ("Tashkent", "Uzbekistan", "UZB", 69.2401, 41.2995, 2500000),
        ("Port Vila", "Vanuatu", "VUT", 168.3273, -17.7333, 50000),
        ("Vatican City", "Vatican City", "VAT", 12.4534, 41.9029, 800),
        ("Caracas", "Venezuela", "VEN", -66.9036, 10.4806, 2100000),
        ("Hanoi", "Vietnam", "VNM", 105.8342, 21.0285, 8000000),
        ("Sana'a", "Yemen", "YEM", 44.2075, 15.3694, 3000000),
        ("Lusaka", "Zambia", "ZMB", 28.2872, -15.3875, 2900000),
        ("Harare", "Zimbabwe", "ZWE", 31.0522, -17.8252, 1500000),
        ("Charlotte Amalie", "US Virgin Islands", "VIR", -64.9307, 18.3419, 18000),
        ("Gibraltar", "Gibraltar", "GIB", -5.3536, 36.1408, 34000),
        ("Nuuk", "Greenland", "GRL", -51.7216, 64.1814, 18000),
        ("George Town", "Cayman Islands", "CYM", -81.3863, 19.2869, 35000),
        ("Hamilton", "Bermuda", "BMU", -64.7830, 32.2946, 1000),
        ("Stanley", "Falkland Islands", "FLK", -57.8517, -51.6944, 2500),
        ("Papeete", "French Polynesia", "PYF", -149.5667, -17.5333, 26000),
        ("Noumea", "New Caledonia", "NCL", 166.4416, -22.2711, 94000),
        ("Saint-Denis", "Reunion", "REU", 55.4481, -20.8821, 150000),
        ("Mamoudzou", "Mayotte", "MYT", 45.2278, -12.7814, 71000)
    ]
    
    # Pad to exactly 200 with synthetic ones if needed (currently ~195)
    while len(capitals_data) < 200:
        i = len(capitals_data)
        capitals_data.append((f"Capital_{i}", "Synthetic Land", "SYN", random.uniform(-180, 180), random.uniform(-60, 80), random.randint(1000, 1000000)))

    capitals_features = []
    lons = [c[3] for c in capitals_data]
    lats = [c[4] for c in capitals_data]
    capitals_bbox = [min(lons), min(lats), max(lons), max(lats)]
    
    for name, country, iso, lon, lat, pop in capitals_data:
        capitals_features.append({
            "type": "Feature",
            "geometry": {"type": "Point", "coordinates": [lon, lat]},
            "properties": {
                "name": name,
                "country": country,
                "iso_a3": iso,
                "population_est": pop
            }
        })
    
    capitals_fc = {
        "type": "FeatureCollection",
        "bbox": capitals_bbox,
        "features": capitals_features
    }
    
    write_json("/Users/suleyman/Projects/DCPRJCT/ToolSites/Datasets/geojson-datasets/world/world-capitals-200.geojson", capitals_fc)

    # 2. Random GPS Tracks (100)
    anchors = [c[3:5] for c in capitals_data[:30]]
    tracks_features = []
    
    for i in range(1, 101):
        start_lon, start_lat = random.choice(anchors)
        num_points = random.randint(50, 500)
        coords = [[start_lon, start_lat]]
        dist = 0.0
        
        curr_lon, curr_lat = start_lon, start_lat
        for _ in range(num_points - 1):
            next_lon = curr_lon + random.gauss(0, 0.0005)
            next_lat = curr_lat + random.gauss(0, 0.0005)
            
            # Haversine distance
            phi1, phi2 = math.radians(curr_lat), math.radians(next_lat)
            dphi = math.radians(next_lat - curr_lat)
            dlambda = math.radians(next_lon - curr_lon)
            a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
            c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
            dist += 6371000 * c
            
            coords.append([next_lon, next_lat])
            curr_lon, curr_lat = next_lon, next_lat
            
        start_time = datetime(2026, 5, 9, random.randint(0, 23), random.randint(0, 59))
        duration = timedelta(seconds=dist / random.uniform(1.2, 5.0)) # 1.2m/s to 5m/s
        end_time = start_time + duration
        mode = random.choice(["bike", "run", "walk"])
        
        tracks_features.append({
            "type": "Feature",
            "geometry": {"type": "LineString", "coordinates": coords},
            "properties": {
                "track_id": i,
                "start_time": start_time.isoformat(),
                "end_time": end_time.isoformat(),
                "distance_m": round(dist, 2),
                "mode": mode
            }
        })
        
    write_json("/Users/suleyman/Projects/DCPRJCT/ToolSites/Datasets/geojson-datasets/transit/random-gps-tracks-100.geojson", {"type": "FeatureCollection", "features": tracks_features})

    # 3. Grid Polygons (2500)
    grid_features = []
    for row in range(50):
        for col in range(50):
            # Center (0,0), size 5x5, each cell 0.1
            # Min Lng -2.5, Min Lat -2.5
            x0 = -2.5 + col * 0.1
            y0 = -2.5 + row * 0.1
            x1 = x0 + 0.1
            y1 = y0 + 0.1
            
            # Sin/Cos value + noise
            val = math.sin(row * 0.1) * math.cos(col * 0.1) + random.uniform(-0.05, 0.05)
            
            grid_features.append({
                "type": "Feature",
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [[
                        [x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]
                    ]]
                },
                "properties": {
                    "row": row,
                    "col": col,
                    "value": round(val, 4)
                }
            })
            
    write_json("/Users/suleyman/Projects/DCPRJCT/ToolSites/Datasets/geojson-datasets/synthetic/grid-polygons-2500.geojson", {"type": "FeatureCollection", "features": grid_features})

    # 4. Airports (1000)
    continents = [
        ("Africa", -17, 51, -35, 37, 0.15),
        ("Asia", 26, 145, 1, 77, 0.3),
        ("Europe", -10, 40, 36, 71, 0.15),
        ("North America", -168, -52, 7, 83, 0.15),
        ("South America", -81, -34, -56, 12, 0.1),
        ("Oceania", 113, 180, -47, 2, 0.1),
        ("Antarctica", -180, 180, -90, -60, 0.05)
    ]
    
    airport_features = []
    used_iatas = set()
    
    for i in range(1000):
        # Pick continent based on probability
        r = random.random()
        acc = 0
        bbox = continents[0]
        for c in continents:
            acc += c[5]
            if r <= acc:
                bbox = c
                break
        
        lon = random.uniform(bbox[1], bbox[2])
        lat = random.uniform(bbox[3], bbox[4])
        
        # Unique IATA
        while True:
            iata = "".join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=3))
            if iata not in used_iatas:
                used_iatas.add(iata)
                break
        
        name = f"City_{i} Intl"
        country_iso = random.choice(capitals_data)[2]
        elevation = random.randint(0, 12000)
        runway_count = random.randint(1, 4)
        
        airport_features.append({
            "type": "Feature",
            "geometry": {"type": "Point", "coordinates": [round(lon, 4), round(lat, 4)]},
            "properties": {
                "name": name,
                "iata": iata,
                "country": country_iso,
                "elevation_ft": elevation,
                "runway_count": runway_count
            }
        })
        
    write_json("/Users/suleyman/Projects/DCPRJCT/ToolSites/Datasets/geojson-datasets/world/airports-with-elevation-1k.geojson", {"type": "FeatureCollection", "features": airport_features})

def write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, separators=(',', ':'))
    count = len(data.get("features", []))
    size = os.path.getsize(path)
    print(f"{path}: {count} features, {size} bytes")

if __name__ == "__main__":
    main()
