from django.core.management.base import BaseCommand
from buses.models import Bus, Route, Schedule
from datetime import time, date, timedelta


class Command(BaseCommand):
    help = 'Populate database with sample bus, route, and schedule data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creating sample data...')
        
        # Create Buses
        buses_data = [
            {'name': 'Volvo Multi-Axle', 'operator': 'RedBus Travels', 'bus_type': 'AC', 'seat_type': 'Sleeper', 'total_seats': 40, 'bus_number': 'MH12AB1234', 'amenities': 'WiFi, Charging Point, Water Bottle, Blanket'},
            {'name': 'Mercedes Luxury', 'operator': 'VRL Travels', 'bus_type': 'AC', 'seat_type': 'Seater', 'total_seats': 45, 'bus_number': 'KA01BC5678', 'amenities': 'WiFi, Charging Point, Water Bottle, Reading Light'},
            {'name': 'Scania Express', 'operator': 'SRS Travels', 'bus_type': 'AC', 'seat_type': 'Semi-Sleeper', 'total_seats': 35, 'bus_number': 'TN22CD9012', 'amenities': 'Charging Point, Water Bottle, Snacks'},
            {'name': 'Ashok Leyland', 'operator': 'KSRTC', 'bus_type': 'Non-AC', 'seat_type': 'Seater', 'total_seats': 50, 'bus_number': 'KA05DE3456', 'amenities': 'Water Bottle'},
            {'name': 'Tata Starbus', 'operator': 'MSRTC', 'bus_type': 'AC', 'seat_type': 'Seater', 'total_seats': 42, 'bus_number': 'MH14EF7890', 'amenities': 'WiFi, Charging Point, Water Bottle'},
            {'name': 'Volvo B11R', 'operator': 'Orange Travels', 'bus_type': 'AC', 'seat_type': 'Sleeper', 'total_seats': 36, 'bus_number': 'AP09GH1234', 'amenities': 'WiFi, Charging Point, Water Bottle, Blanket, Pillow'},
            {'name': 'Scania Metrolink', 'operator': 'Parveen Travels', 'bus_type': 'AC', 'seat_type': 'Semi-Sleeper', 'total_seats': 40, 'bus_number': 'TG07IJ5678', 'amenities': 'Charging Point, Water Bottle, Snacks, Reading Light'},
            {'name': 'BharatBenz', 'operator': 'Jabbar Travels', 'bus_type': 'AC', 'seat_type': 'Seater', 'total_seats': 48, 'bus_number': 'KA03KL9012', 'amenities': 'WiFi, Charging Point, Water Bottle'},
            {'name': 'Eicher Skyline', 'operator': 'National Travels', 'bus_type': 'Non-AC', 'seat_type': 'Seater', 'total_seats': 52, 'bus_number': 'RJ14MN3456', 'amenities': 'Water Bottle'},
            {'name': 'Volvo 9600', 'operator': 'Greenline Travels', 'bus_type': 'AC', 'seat_type': 'Sleeper', 'total_seats': 38, 'bus_number': 'DL08OP7890', 'amenities': 'WiFi, Charging Point, Water Bottle, Blanket, Entertainment'},
        ]
        
        buses = []
        for bus_data in buses_data:
            bus, created = Bus.objects.get_or_create(
                bus_number=bus_data['bus_number'],
                defaults=bus_data
            )
            buses.append(bus)
            if created:
                self.stdout.write(f'Created bus: {bus.name}')
        
        # Create Routes
        routes_data = [
            {'source': 'Mumbai', 'destination': 'Pune', 'distance': 150, 'duration': '3h 30m'},
            {'source': 'Delhi', 'destination': 'Jaipur', 'distance': 280, 'duration': '5h 30m'},
            {'source': 'Bangalore', 'destination': 'Chennai', 'distance': 350, 'duration': '7h 00m'},
            {'source': 'Hyderabad', 'destination': 'Vijayawada', 'distance': 275, 'duration': '5h 00m'},
            {'source': 'Pune', 'destination': 'Goa', 'distance': 450, 'duration': '10h 00m'},
            {'source': 'Chennai', 'destination': 'Coimbatore', 'distance': 500, 'duration': '8h 30m'},
            {'source': 'Ahmedabad', 'destination': 'Udaipur', 'distance': 260, 'duration': '5h 30m'},
            {'source': 'Kolkata', 'destination': 'Siliguri', 'distance': 560, 'duration': '12h 00m'},
        ]
        
        routes = []
        for route_data in routes_data:
            route, created = Route.objects.get_or_create(
                source=route_data['source'],
                destination=route_data['destination'],
                defaults=route_data
            )
            routes.append(route)
            if created:
                self.stdout.write(f'Created route: {route.source} to {route.destination}')
        
        # Create Schedules
        schedules_data = [
            # Mumbai to Pune
            {'bus': buses[0], 'route': routes[0], 'departure_time': time(6, 0), 'arrival_time': time(9, 30), 'fare_per_seat': 500, 'boarding_points': 'Dadar, Kurla, Vashi', 'dropping_points': 'Wakdewadi, Swargate, Katraj'},
            {'bus': buses[1], 'route': routes[0], 'departure_time': time(14, 30), 'arrival_time': time(18, 0), 'fare_per_seat': 600, 'boarding_points': 'Borivali, Thane, Panvel', 'dropping_points': 'Hinjewadi, Pimpri, Shivajinagar'},
            {'bus': buses[3], 'route': routes[0], 'departure_time': time(22, 0), 'arrival_time': time(1, 30), 'fare_per_seat': 400, 'boarding_points': 'Mumbai Central, Dadar', 'dropping_points': 'Pune Station, Swargate'},
            
            # Delhi to Jaipur
            {'bus': buses[2], 'route': routes[1], 'departure_time': time(7, 0), 'arrival_time': time(12, 30), 'fare_per_seat': 650, 'boarding_points': 'Kashmere Gate, Anand Vihar', 'dropping_points': 'Sindhi Camp, Railway Station'},
            {'bus': buses[4], 'route': routes[1], 'departure_time': time(16, 0), 'arrival_time': time(21, 30), 'fare_per_seat': 700, 'boarding_points': 'Majnu Ka Tilla, ISBT', 'dropping_points': 'Vaishali Nagar, Malviya Nagar'},
            
            # Bangalore to Chennai
            {'bus': buses[5], 'route': routes[2], 'departure_time': time(21, 0), 'arrival_time': time(4, 0), 'fare_per_seat': 900, 'boarding_points': 'Majestic, Electronic City, Silk Board', 'dropping_points': 'Koyambedu, T Nagar, Adyar'},
            {'bus': buses[6], 'route': routes[2], 'departure_time': time(23, 30), 'arrival_time': time(6, 30), 'fare_per_seat': 850, 'boarding_points': 'Whitefield, Marathahalli, HSR Layout', 'dropping_points': 'Guindy, Velachery, OMR'},
            
            # Hyderabad to Vijayawada
            {'bus': buses[7], 'route': routes[3], 'departure_time': time(8, 0), 'arrival_time': time(13, 0), 'fare_per_seat': 550, 'boarding_points': 'MGBS, Dilsukhnagar, LB Nagar', 'dropping_points': 'Benz Circle, Governorpet, Auto Nagar'},
            {'bus': buses[8], 'route': routes[3], 'departure_time': time(20, 0), 'arrival_time': time(1, 0), 'fare_per_seat': 450, 'boarding_points': 'Secunderabad, Uppal', 'dropping_points': 'Railway Station, Benz Circle'},
            
            # Pune to Goa
            {'bus': buses[9], 'route': routes[4], 'departure_time': time(18, 0), 'arrival_time': time(4, 0), 'fare_per_seat': 1200, 'boarding_points': 'Swargate, Wakdewadi, Katraj', 'dropping_points': 'Panaji, Mapusa, Calangute'},
            
            # Chennai to Coimbatore
            {'bus': buses[0], 'route': routes[5], 'departure_time': time(22, 0), 'arrival_time': time(6, 30), 'fare_per_seat': 800, 'boarding_points': 'Koyambedu, Guindy, Tambaram', 'dropping_points': 'Gandhipuram, RS Puram, Peelamedu'},
            
            # Ahmedabad to Udaipur
            {'bus': buses[1], 'route': routes[6], 'departure_time': time(9, 0), 'arrival_time': time(14, 30), 'fare_per_seat': 600, 'boarding_points': 'Geeta Mandir, Paldi, Satellite', 'dropping_points': 'Udaipole, Hiran Magri, Fateh Sagar'},
            
            # Kolkata to Siliguri
            {'bus': buses[2], 'route': routes[7], 'departure_time': time(19, 0), 'arrival_time': time(7, 0), 'fare_per_seat': 1000, 'boarding_points': 'Esplanade, Howrah, Salt Lake', 'dropping_points': 'Tenzing Norgay Bus Terminus, Hill Cart Road'},
        ]
        
        for schedule_data in schedules_data:
            schedule, created = Schedule.objects.get_or_create(
                bus=schedule_data['bus'],
                route=schedule_data['route'],
                departure_time=schedule_data['departure_time'],
                defaults={
                    'arrival_time': schedule_data['arrival_time'],
                    'fare_per_seat': schedule_data['fare_per_seat'],
                    'boarding_points': schedule_data['boarding_points'],
                    'dropping_points': schedule_data['dropping_points'],
                    'days_of_operation': 'Daily',
                    'is_active': True
                }
            )
            if created:
                self.stdout.write(f'Created schedule: {schedule}')
        
        self.stdout.write(self.style.SUCCESS('Successfully created sample data!'))
        self.stdout.write(f'Created {len(buses)} buses, {len(routes)} routes, and {len(schedules_data)} schedules')
