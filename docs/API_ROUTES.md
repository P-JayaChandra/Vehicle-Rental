# Web Routes Reference

All HTTP routes defined in [`app.py`](../app.py).

| Route | Methods | Access | Handler | Purpose |
|---|---|---|---|---|
| `/` | `GET` | Public | `index` | Landing page with up to 6 featured active vehicles |
| `/vehicles` | `GET` | Public | `vehicles` | Searchable catalogue with optional `category` and `q` filters |
| `/vehicle/<int:vehicle_id>` | `GET` | Public | `vehicle_detail` | Detailed view of a single active vehicle |
| `/register` | `GET`, `POST` | Public | `register` | Customer account registration |
| `/login` | `GET`, `POST` | Public | `login` | Session-based login with optional `next` redirect |
| `/logout` | `GET` | Public | `logout` | Clear session and redirect to home |
| `/book/<int:vehicle_id>` | `GET`, `POST` | Authenticated | `book` | Validate dates, check overlap, compute quote, create pending booking |
| `/payment/<int:booking_id>` | `GET`, `POST` | Owner | `payment` | Demo-only payment simulation and booking confirmation |
| `/my-bookings` | `GET` | Authenticated | `my_bookings` | Customer booking history |
| `/booking/<int:booking_id>` | `GET` | Owner | `booking_detail` | Single booking details and status |
| `/booking/<int:booking_id>/cancel` | `POST` | Owner | `cancel_booking` | Cancel eligible future booking (marks paid demo bookings as refund simulated) |
| `/admin` | `GET` | Admin | `admin_dashboard` | Summary metrics (vehicles, users, bookings, paid revenue) |
| `/admin/vehicles` | `GET`, `POST` | Admin | `admin_vehicles` | List vehicles and add new inventory |
| `/admin/vehicle/<int:vehicle_id>/toggle` | `POST` | Admin | `toggle_vehicle` | Toggle vehicle `active` availability flag |
| `/admin/bookings` | `GET` | Admin | `admin_bookings` | View all customer bookings |
| `/admin/booking/<int:booking_id>/status` | `POST` | Admin | `admin_booking_status` | Update booking status (`Pending`, `Confirmed`, `Cancelled`, `Completed`) |

## Error Handlers
- `403 Forbidden` — rendered with `templates/error.html`
- `404 Not Found` — rendered with `templates/error.html`

## CLI Commands
- `flask --app app init-db` — creates tables and inserts demo admin + sample vehicles
