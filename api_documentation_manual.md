1. Signup

POST
/users/signup

Request body:
{
  "name": "Santhiya",
  "email": "santhiyasm15@gmail.com",
  "date_of_birth": "2004-12-15",
  "mobile_number": "7502305712",
  "password":"Santhiya@15"
}

Response body:
{
  "name": "Santhiya",
  "email": "santhiyasm15@gmail.com",
  "date_of_birth": "2004-12-15",
  "mobile_number": "7502305712",
  "id": 1,
  "role_id": 1,
  "status": "logout",
  "created_at": "2025-11-11T21:25:53.183651+05:30",
  "updated_at": "2025-11-11T21:25:53.183651+05:30"
}

2. Create User

POST
/users/create-user

Request body:
{
  "name": "Saranya",
  "email": "santhiyasm04@gmail.com",
  "date_of_birth": "2002-02-15",
  "mobile_number": "9994110162",
  "role_id": 2,
  "Password":"Saranya@15"
}

Response body:
{
  "name": "Saranya",
  "email": "santhiyasm04@gmail.com",
  "date_of_birth": "2002-02-15",
  "mobile_number": "9994110162",
  "id": 2,
  "role_id": 1,
  "status": "logout",
  "created_at": "2025-11-11T21:34:47.711386+05:30",
  "updated_at": "2025-11-11T21:34:47.711386+05:30"
}

3.Get all users

GET
/users/

Request body:
-

Response body:
[
  {
    "name": "Santhiya",
    "email": "santhiyasm15@gmail.com",
    "date_of_birth": "2004-12-15",
    "mobile_number": "7502305712",
    "id": 1,
    "role_id": 2,
    "status": "login",
    "created_at": "2025-11-11T21:25:53.183651+05:30",
    "updated_at": "2025-11-11T21:34:39.777613+05:30"
  },
  {
    "name": "Saranya",
    "email": "santhiyasm04@gmail.com",
    "date_of_birth": "2002-02-15",
    "mobile_number": "9994110162",
    "id": 2,
    "role_id": 1,
    "status": "logout",
    "created_at": "2025-11-11T21:34:47.711386+05:30",
    "updated_at": "2025-11-11T21:34:47.711386+05:30"
  }
]

4. Search users

GET
/users/search

Request body:
{
    "column":"status",
    "value":"login"
}

Response body:
[
  {
    "id": 1,
    "date_of_birth": "2004-12-15T00:00:00+05:30",
    "password": "$argon2id$v=19$m=65536,t=3,p=4$qXXunZOyFgLgvFdqjfF+jw$pztWuk2EzQjhCEzECdWMGkk93rDQI5EVZnBxfcGnHf4",
    "updated_at": "2025-11-11T21:34:39.777613+05:30",
    "status": "login",
    "name": "Santhiya",
    "email": "santhiyasm15@gmail.com",
    "mobile_number": "7502305712",
    "created_at": "2025-11-11T21:25:53.183651+05:30",
    "role_id": 2
  }
]

5. Get profile

GET
/users/profile

Request body:
-

Response body:
{
  "name": "Santhiya",
  "email": "santhiyasm15@gmail.com",
  "date_of_birth": "2004-12-15",
  "mobile_number": "7502305712",
  "id": 1,
  "role_id": 2,
  "status": "login",
  "created_at": "2025-11-11T21:25:53.183651+05:30",
  "updated_at": "2025-11-11T21:34:39.777613+05:30"
}

6. Login

POST
/users/login

Request body:
{
    "email":"santhiyasm15@gmail.com",
    "password":"Santhiya@15"
}

Request body:
{
  "message": "Login successful",
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJzYW50aGl5YXNtMTVAZ21haWwuY29tIiwiaWQiOjEsInJvbGVfaWQiOjIsImV4cCI6MTc2Mjg3ODQ4OSwidHlwZSI6ImFjY2VzcyIsInNjb3BlcyI6WyJhZG1pbjpmdWxsIl0sImp0aSI6ImRlNGFkNzJhLWEzMzAtNDBlMC05NGJjLTgwMTM5NTQ5NzIyNSJ9._wkB_hPRDw53fXvyn3BlnsA_mVFW9S9OFbZ_-QlgGgs",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJzYW50aGl5YXNtMTVAZ21haWwuY29tIiwiaWQiOjEsInJvbGVfaWQiOjIsImV4cCI6MTc2MzQ4MjM4OSwidHlwZSI6InJlZnJlc2giLCJqdGkiOiI5N2I2MDFiYS1iMDM2LTRiMjMtODQ4Mi03ZWNmM2VmNDFhMmIifQ._MDiLPTqHTYr6JhitFKc6Gc6wqFEwqw0HVERtRli-Qc",
  "token_type": "bearer"
}

7. Logout

POST
/users/logout

Request body:
-

Response body:
{
  "message": "User logged out successfully"
}

8. Reset password

PUT
/users/reset-password

Request body:
{
    "email":"santhiyasm04@gmail.com",
    "password":"Saranya@123"
}

Response body:
{
  "message": "Password changed successfully"
}

9. Update user

PUT
/users/update-profile

Request body:
{
  "name": null,
  "email": null,
  "date_of_birth": null,
  "mobile_number": "8456435332"
}

Response body:
{
  "name": "Santhiya",
  "email": "santhiyasm15@gmail.com",
  "date_of_birth": "2004-12-15",
  "mobile_number": "8456435332",
  "id": 1,
  "role_id": 2,
  "status": "login",
  "created_at": "2025-11-11T21:25:53.183651+05:30",
  "updated_at": "2025-11-11T21:47:17.052771+05:30"
}

10. Account Deletion Request

POST
/users/account-deletion-request

Request body:
-

Response body:
{
  "requested_at": "2025-11-11T21:49:31.534515+05:30",
  "id": 1,
  "status": "Pending",
  "user_id": 2,
  "replied_at": "2025-11-11T21:49:31.534515+05:30"
}

11. Reply Account Deletion Request

DELETE
/users/{request_id}

Request body:
{
    "request_id":1,
    "status":"Accept"
}

Response body:
{
  "requested_at": "2025-11-11T21:49:31.534515+05:30",
  "id": 1,
  "status": "Accept",
  "user_id": 2,
  "replied_at": "2025-11-11T21:51:20.701190+05:30"
}

12. Get Account Deletion Request

GET
/users/account-deletion-requests

Request body:
-

Response body:
[
  {
    "requested_at": "2025-11-11T21:49:31.534515+05:30",
    "id": 1,
    "status": "Accept",
    "user_id": 2,
    "replied_at": "2025-11-11T21:51:20.701190+05:30"
  }
]

13. Add Role

POST
/roles/create

Request body:
{
    "role_name":"user",
    "scopes":[2,3,4]
}

Response body:
{
  "role_name": "user",
  "id": 1,
  "created_at": "2025-11-11T22:11:47.705218+05:30"
}

14. Get all roles

GET
/roles/

Request body:
-

Response body:
[
  {
    "role_name": "user",
    "id": 1,
    "created_at": "2025-11-11T22:29:50.221011+05:30"
  },
  {
    "role_name": "admin",
    "id": 2,
    "created_at": "2025-11-11T22:30:19.996486+05:30"
  }
]

15. Delete role

DELETE
/roles/{role_id}

Request body:
{
    "role_id":2
}

Response body:
{
  "message": "User role deleted successfully"
}

16. Create Scope

POST
/scopes/create

Request body:
{
  "scope": "admin:full",
  "description": "Admin has access to all resources"
}

Response body:
{
  "scope": "admin:full",
  "description": "Admin has access to all resources",
  "id": 1,
  "created_at": "2025-11-11T22:09:17.942104+05:30"
}

17. Get all scopes

GET
/scopes

Request body:
-

Response body:
[
  {
    "scope": "admin:full",
    "description": "Admin has access to all resources",
    "id": 1,
    "created_at": "2025-11-11T22:27:21.682910+05:30"
  },
  {
    "scope": "users:read",
    "description": "Read access to user resource",
    "id": 2,
    "created_at": "2025-11-11T22:27:48.016114+05:30"
  },
  {
    "scope": "payment:write",
    "description": "Write access to payment resource",
    "id": 3,
    "created_at": "2025-11-11T22:28:28.273097+05:30"
  },
  {
    "scope": "bookings:write",
    "description": "Write access to bookings resource",
    "id": 4,
    "created_at": "2025-11-11T22:28:44.999671+05:30"
  },
  {
    "scope": "feedback:write",
    "description": "Write access to feedback resource",
    "id": 5,
    "created_at": "2025-11-11T22:29:03.500160+05:30"
  }
]

18. Delete scope

DELETE
/scopes/{scope_id}

Request body:
{
    "scope_id":5
}

Response body:
{
  "message": "Scope deleted successfully"
}

19. Add scope to role

POST
/role/{role_id}/scope/{scope_id}

Request body:
{
    "role_id":1,
    "scope_id":5
}

Response body:
{
  "scope_id": 5,
  "role_id": 1
}

20. Remove scope from role

DELETE
/role/{role_id}/scope/{scope_id}

Request body:
{
    "role_id":1,
    "scope_id":5
}

Response body:
{
  "message": "Scope 4 for this role 1 is deleted successfully"
}

21. Create room

POST
/rooms/create

Request body:
{
  "room_type_id": 1,
  "price": 2500,
  "status": "Available",
  "capacity": 2,
  "details": "City view",
  "image_url": "https://raw.githubusercontent.com/Santhiya-sm-15/EazyStay-Images/main/images/rooms/room_1.jpg"
  "amenities":[1,2]
}

Response body:
{
  "room_type_id": 1,
  "price": 2500,
  "status": "Available",
  "capacity": 2,
  "details": "City view",
  "id": 1,
  "image_url": "https://raw.githubusercontent.com/Santhiya-sm-15/EazyStay-Images/main/images/rooms/room_1.jpg",
  "created_at": "2025-11-11T23:13:07.843936+05:30",
  "updated_at": "2025-11-11T23:13:07.843936+05:30"
}

22. Search rooms

GET
/rooms/search

Request body:
{
    "column":"room_type",
    "value":"deluxe"
}

Response body:
[
  {
    "room_type_id": 1,
    "price": 2500,
    "status": "Available",
    "capacity": 2,
    "details": "City view",
    "id": 1,
    "image_url": "https://raw.githubusercontent.com/Santhiya-sm-15/EazyStay-Images/main/images/rooms/room_1.jpg",
    "created_at": "2025-11-11T23:13:07.843936+05:30",
    "updated_at": "2025-11-11T23:13:07.843936+05:30"
  }
]

23. Search rooms by price

GET
/rooms/search-by-price

Request-body:
{
    "min_price":2000,
    "max_price":3000
}

Response body:
[
  {
    "room_type_id": 1,
    "price": 2500,
    "status": "Available",
    "capacity": 2,
    "details": "City view",
    "id": 1,
    "image_url": "https://raw.githubusercontent.com/Santhiya-sm-15/EazyStay-Images/main/images/rooms/room_1.jpg",
    "created_at": "2025-11-11T23:13:07.843936+05:30",
    "updated_at": "2025-11-11T23:13:07.843936+05:30"
  }
]

24. Get room by id

GET
/rooms/{room_id}

Request body:
{
    "room_id":1
}

Response body:
{
  "room_type_id": 1,
  "price": 2500,
  "status": "Available",
  "capacity": 2,
  "details": "City view",
  "id": 1,
  "image_url": "https://raw.githubusercontent.com/Santhiya-sm-15/EazyStay-Images/main/images/rooms/room_1.jpg",
  "created_at": "2025-11-11T23:13:07.843936+05:30",
  "updated_at": "2025-11-11T23:13:07.843936+05:30"
}

25. Update room

PUT
/rooms/{room_id}

Request body:
{
  "room_id": 1,  
  "room_type_id": null,
  "price": null,
  "status": "Maintenance",
  "capacity": null,
  "details": null
}

Response body:
{
  "room_type_id": 1,
  "price": 2500,
  "status": "Maintenance",
  "capacity": 2,
  "details": "City view",
  "id": 1,
  "image_url": "https://raw.githubusercontent.com/Santhiya-sm-15/EazyStay-Images/main/images/rooms/room_1.jpg",
  "created_at": "2025-11-11T23:13:07.843936+05:30",
  "updated_at": "2025-11-11T23:23:16.261351+05:30"
}

26. Delete room

DELETE
/rooms/{room_id}

Request body:
{
    "room_id":1
}

Response body:
{
    "detail":"Room deleted successfully"
}

27. Get all rooms

GET
/rooms/

Request body:
-

Response body:
[
  {
    "room_type_id": 2,
    "price": 3500,
    "status": "Available",
    "capacity": 3,
    "details": "Room with Balcony",
    "id": 2,
    "image_url": "https://raw.githubusercontent.com/Santhiya-sm-15/EazyStay-Images/main/images/rooms/suite1.jpg",
    "created_at": "2025-11-11T23:16:00.262742+05:30",
    "updated_at": "2025-11-11T23:16:00.262742+05:30"
  },
  {
    "room_type_id": 3,
    "price": 4500,
    "status": "Available",
    "capacity": 5,
    "details": "Spacious room",
    "id": 3,
    "image_url": "https://raw.githubusercontent.com/Santhiya-sm-15/EazyStay-Images/main/images/rooms/family1.jpg",
    "created_at": "2025-11-11T23:16:29.714520+05:30",
    "updated_at": "2025-11-11T23:16:29.714520+05:30"
  },
  {
    "room_type_id": 1,
    "price": 2500,
    "status": "Maintenance",
    "capacity": 2,
    "details": "City view",
    "id": 1,
    "image_url": "https://raw.githubusercontent.com/Santhiya-sm-15/EazyStay-Images/main/images/rooms/room_1.jpg",
    "created_at": "2025-11-11T23:13:07.843936+05:30",
    "updated_at": "2025-11-11T23:23:16.261351+05:30"
  }
]

28. Update room image

PUT
/rooms/update-image/{room_id}

Request body:
{
    "room_id":1,
    "new_image_url": "https://raw.githubusercontent.com/Santhiya-sm-15/EazyStay-Images/main/images/rooms/deluxe1.jpg"
}

Response body:
{
  "message": "Image updated successfully",
  "new_image_url": "https://raw.githubusercontent.com/Santhiya-sm-15/EazyStay-Images/main/images/rooms/deluxe1.jpg"
}

29. Add amenity to room

POST
/room/{room_id}/amenity/{amenity_id}

Request body:
{
    "room_id":1,
    "amenity_id":1
}

Response body:
{
  "message": "Room 1 with Amenity 1 is added successfully."
}

30. Remove amenity from room

DELETE
/room/{room_id}/amenity/{amenity_id}

Request body:
{
    "room_id":1,
    "amenity_id":1
}

Response body:
{
  "message": "Room 1 with Amenity 1 is deleted successfully."
}

31. Add room type

POST
/room-types/create

Request body:
{
  "type_name": "Deluxe",
  "description": "Comfortable bed with queen room"
}

Response body:
{
  "type_name": "Deluxe",
  "description": "Comfortable bed with queen room",
  "id": 1,
  "created_at": "2025-11-11T22:54:33.499324+05:30",
  "updated_at": "2025-11-11T22:54:33.499324+05:30"
}

32. Get all room types

GET
/room-types/

Request body:
-

Response body:
[
  {
    "type_name": "Deluxe",
    "description": "Comfortable bed with queen room",
    "id": 1,
    "created_at": "2025-11-11T22:54:33.499324+05:30",
    "updated_at": "2025-11-11T22:54:33.499324+05:30"
  },
  {
    "type_name": "Suite",
    "description": "Standard large rooms",
    "id": 2,
    "created_at": "2025-11-11T22:55:49.402983+05:30",
    "updated_at": "2025-11-11T22:55:49.402983+05:30"
  },
  {
    "type_name": "Family",
    "description": "Spacious room with king size bed",
    "id": 3,
    "created_at": "2025-11-11T22:56:17.036911+05:30",
    "updated_at": "2025-11-11T22:56:17.036911+05:30"
  }
]

33. Get room type by id

GET
/room-types/{room_type_id}

Request body:
{
  "room_type_id": 1
}

Response body:
{
  "type_name": "Deluxe",
  "description": "Comfortable bed with queen room",
  "id": 1,
  "created_at": "2025-11-11T22:54:33.499324+05:30",
  "updated_at": "2025-11-11T22:54:33.499324+05:30"
}

34. Update room type

PUT
/room-types/{room_type_id}

Request body:
{
    "room_type_id": 1,
    "type_name": null,
    "description": "Comfortable bed with queen room"
}

Response body:
{
  "type_name": "Deluxe",
  "description": "Comfortable room with queen bed",
  "id": 1,
  "created_at": "2025-11-11T22:54:33.499324+05:30",
  "updated_at": "2025-11-11T23:00:20.268304+05:30"
}

35. Delete room type

DELETE
/room-types/{room_type_id}

Request body:
{
  "room_type_id": 3
}

Response body:
{
  "message": "Room Type deleted successfully"
}

36. Create amenity

POST
/amenities/create

Request body:
{
  "name": "wi-fi",
  "description": "High speed internet"
}

Response body:
{
  "name": "wi-fi",
  "description": "High speed internet",
  "id": 1,
  "created_at": "2025-11-11T23:03:35.359521+05:30",
  "updated_at": "2025-11-11T23:03:35.359521+05:30"
}

37. Get all amenity

GET
/amenities/

Request body:
-

Response body:
[
  {
    "name": "wi-fi",
    "description": "High speed internet",
    "id": 1,
    "created_at": "2025-11-11T23:03:35.359521+05:30",
    "updated_at": "2025-11-11T23:03:35.359521+05:30"
  },
  {
    "name": "working desk",
    "description": "Comfortable space for working",
    "id": 2,
    "created_at": "2025-11-11T23:05:02.786545+05:30",
    "updated_at": "2025-11-11T23:05:02.786545+05:30"
  }
]

38. Get amenity by id

GET
/amenities/{amenity_id}

Request body:
{
    "amenity_id":1
}

Response body:
{
  "name": "wi-fi",
  "description": "High speed internet",
  "id": 1,
  "created_at": "2025-11-11T23:03:35.359521+05:30",
  "updated_at": "2025-11-11T23:03:35.359521+05:30"
}

39. Upadate amenity

PUT
/amenities/{amenity_id}

Request body:
{
    "amenity_id": 2,
    "name": null,
    "description": "Comfortable working table with charge ports"
}

Response body:
{
  "name": "working desk",
  "description": "Comfortable working table with charge ports",
  "id": 2,
  "created_at": "2025-11-11T23:05:02.786545+05:30",
  "updated_at": "2025-11-11T23:07:39.759315+05:30"
}

40. Delete amenity

DELETE
/amenities/{amenity_id}

Request body:
{
    "amenity_id": 1
}

Response body:
{
  "message": "Amenity deleted successfully"
}

41. Book room

POST
/bookings/book-room

Request body:
{
  "checkin": "2025-11-15",
  "checkout": "2025-11-17",
  "rooms": [
    1,
    2
  ]
}

Response body:
{
  "id": 1,
  "user_id": 2,
  "checkin": "2025-11-15",
  "checkout": "2025-11-17",
  "rooms": [
    1,
    2
  ],
  "price": 228000,
  "status": "Upcoming",
  "booked_at": "2025-11-11T23:40:48.594997+05:30",
  "updated_at": "2025-11-11T23:40:48.594997+05:30"
}

42. Get available rooms

GET
/bookings/availble-rooms

Request body:
{
    "checkin":2025-11-15,
    "checkout":2025-11-17,
    "number_of_rooms":1,
    "number_of_people":1
}

Response body:
[
  {
    "room_id": 2,
    "type_name": "Suite",
    "price": 3500,
    "capacity": 3,
    "amenities": [
      "working desk",
      "wi-fi"
    ],
    "details": "Room with Balcony",
    "status": "Available"
  },
  {
    "room_id": 3,
    "type_name": "Family",
    "price": 4500,
    "capacity": 5,
    "amenities": [
      "working desk",
      "wi-fi"
    ],
    "details": "Spacious room",
    "status": "Available"
  },
  {
    "room_id": 1,
    "type_name": "Deluxe",
    "price": 2500,
    "capacity": 2,
    "amenities": [
      "working desk",
      "wi-fi"
    ],
    "details": "City view",
    "status": "Available"
  }
]

43. Reschedule booking

PUT
/bookings/reschedule/{booking_id}

Request body:
{
    "booking_id":1,
    "checkin":2025-11-18,
    "checkout":2025-11-20
}

Response body:
{
  "id": 1,
  "checkin": "2025-11-18",
  "checkout": "2025-11-20",
  "status": "Rescheduled",
  "rooms": [
    2,
    1
  ]
}

44. Cancel booking

PUT
/bookings/cancel/{booking_id}

Request body:
{
    "booking_id":1,
    "rooms":[2]
}

Response body:
{
  "id": 1,
  "checkin": "2025-11-18T00:00:00+05:30",
  "checkout": "2025-11-20T00:00:00+05:30",
  "booked_rooms": [
    1
  ],
  "cancelled_rooms": [
    2
  ],
  "refund": 2500
}

45. Mark checkin

PUT
/bookings/check-in/{booking_id}

Request body:
{
    "booking_id":1
}

Response body:
{
  "booking_id": 1,
  "status": "Ongoing"
}

46. Mark checkout

PUT
/bookings/check-out/{booking_id}

Request body:
{
    "booking_id":1
}

Response body:
{
  "booking_id": 1,
  "status": "Completed"
}

47. Get bookings

GET
/bookings/

Request body:
{
    "sort_by":"date",
    "sort_order":"Ascending"
}

Response body:
[
  {
    "id": 1,
    "user_id": 2,
    "checkin": "2025-11-18T00:00:00+05:30",
    "checkout": "2025-11-20T00:00:00+05:30",
    "rooms": [
      1
    ],
    "status": "Ongoing",
    "booked_at": "2025-11-11T23:40:48.594997+05:30",
    "updated_at": "2025-11-11T23:52:00.003794+05:30"
  }
]

48. Filter bookings

GET
/bookings/filter

Request body:
{
    "status":["Ongoing","Completed"],
    from_date:null,
    to_date:null
}

Response body:
[
  {
    "id": 1,
    "user_id": 2,
    "checkin": "2025-11-18T00:00:00+05:30",
    "checkout": "2025-11-20T00:00:00+05:30",
    "rooms": [
      1
    ],
    "status": "Ongoing",
    "booked_at": "2025-11-11T23:40:48.594997+05:30",
    "updated_at": "2025-11-11T23:52:00.003794+05:30"
  }
]

49. Make payment

POST
/payments/make-payment

Request body:
{
  "booking_id": 1,
  "payment_mode": "UPI",
  "coupon_id": null
}

Response body:
{
  "booking_id": 1,
  "payment_mode": "UPI",
  "coupon_id": null,
  "id": "2c2cae0f-4a27-4578-8782-64fa9344443c",
  "status": "Completed",
  "paid_at": "2025-11-11T23:43:02.061270+05:30"
}

50. Get all refunds

GET
/payments/refund

Request body:
-

Response body:
[
  {
    "id": "a4537874-b037-4dcd-b781-e900d36145a4",
    "booking_id": 1,
    "amount": 2500,
    "refund_at": "2025-11-11T23:49:14.661615+05:30"
  }
]

51. Add feedback

POST
/feedback/add/{booking_id}

Request body:
{
  "booking_id": 1,
  "comment": "nice",
  "rating": 4
}

Response body:
{
  "booking_id": 1,
  "comment": "nice",
  "rating": 4,
  "id": 1,
  "created_at": "2025-11-12T00:01:09.827358+05:30",
  "updated_at": "2025-11-12T00:01:09.827358+05:30"
}

52. Edit feedback

PUT
/feedback/edit/{booking_id}

Request body:
{
  "booking_id": 1,
  "comment": "nice place & good ambience",
  "rating": null
}

Response body:
{
  "booking_id": 1,
  "comment": "nice place & good ambience",
  "rating": 4,
  "id": 1,
  "created_at": "2025-11-12T00:01:09.827358+05:30",
  "updated_at": "2025-11-12T00:02:26.963347+05:30"
}

53. Add feedback to testimonial

PUT
/feedback/add-to-testimonial/{feedback_id}

Request body:
{
  "feedback_id": 1
}

Response body:
{
  "message": "Feedback added to testimonial"
}

54. Remove feedback from testimonial

PUT
/feedback/remove-from-testimonial/{feedback_id}

Request body:
{
  "feedback_id": 1
}

Response body:
{
  "message": "Feedback removed from testimonial"
}

55. Create coupon

POST
/create/coupon

Request body:
{
  "coupon_id": "WELCOME25",
  "coupon_type_id": 2,
  "description": "First time booking",
  "count": 50,
  "expiry_date": "2025-12-31",
  "discount_percentage": 25
}

Response_body:
{
  "coupon_id": "WELCOME25",
  "coupon_type_id": 2,
  "description": "First time booking",
  "count": 50,
  "expiry_date": "2025-12-31",
  "discount_percentage": 25,
  "created_at": "2025-11-12T00:00:00"
}

56. Get all coupons

GET
/coupons/

Request body:
-

Response body:
[
  {
    "coupon_id": "WELCOME25",
    "coupon_type_id": 2,
    "description": "First time booking",
    "count": 50,
    "expiry_date": "2025-12-31",
    "discount_percentage": 25,
    "created_at": "2025-11-12T00:00:00"
  }
]

57. Get applicable coupons:

GET
/coupons/applicable-coupons

Request body:
-

Response body:
[
  {
    "coupon_id": "WELCOME25",
    "coupon_type_id": 2,
    "description": "First time booking",
    "count": 50,
    "expiry_date": "2025-12-31",
    "discount_percentage": 25,
    "created_at": "2025-11-12T00:00:00"
  }
]

58. Get coupon by id

GET
/coupons/{coupon_id}

Request body:
{
  "coupon_id": "WELCOME25"
}

Response body:
{
  "coupon_id": "WELCOME25",
  "coupon_type_id": 2,
  "description": "First time booking",
  "count": 50,
  "expiry_date": "2025-12-31",
  "discount_percentage": 25,
  "created_at": "2025-11-12T00:00:00"
}

59. Delete Coupon

DELETE
/coupons/{coupon_id}

Request body:
{
  "coupon_id": "WELCOME25"
}

Response body:
{
  "message": "Coupon deleted successfully"
}

60. Create coupon type

POST
/coupon-type/create

Request body:
{
  "coupon_type_name": "First time user"
}

Response body:
{
  "coupon_type_name": "First time user",
  "id": 1,
  "created_at": "2025-11-12T00:00:00"
}

61. Get all coupon types

GET
/coupon-types/

Request body:
-

Response body:
[
  {
    "coupon_type_name": "First time user",
    "id": 1,
    "created_at": "2025-11-12T00:00:00"
  }
]

62. Get coupon-type by id

GET
/coupon-types/{coupon_type_id}

Request body:
{
  "coupon_type_id": 1
}

Response body:
{
  "coupon_type_name": "First time user",
  "id": 1,
  "created_at": "2025-11-12T00:00:00"
}

63. Delete coupon type

DELETE
/coupon/{coupon_type_id}

Request body:
{
  "coupon_type_id": 1
}

Response body:
{
  "message": "Coupon Type deleted successfully"
}

64. 