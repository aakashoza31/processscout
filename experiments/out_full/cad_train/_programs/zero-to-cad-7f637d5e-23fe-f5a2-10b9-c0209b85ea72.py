import sand3d as s3d
import math
BASE_RADIUS = 30
TOP_RADIUS = 20
SEAT_HEIGHT = 40
BASE_FILLET_RADIUS = 2
CENTRAL_BORE_DIAMETER = 10
COUNTERBORE_DIAMETER = 5
COUNTERBORE_DEPTH = 8
COUNTERBORE_CHAMFER = 0.5

slope = (BASE_RADIUS - TOP_RADIUS) / SEAT_HEIGHT
normal = math.sqrt(1 + slope * slope)
center_z = BASE_FILLET_RADIUS
center_r = BASE_RADIUS - slope * center_z - BASE_FILLET_RADIUS / normal
start_angle = -90
tangent_angle = math.degrees(math.atan(slope))
# Revolve profile coordinates are (radius, height); use an arc for the tangent lower fillet.
top_chamfer_height = COUNTERBORE_CHAMFER / normal
top_start_z = SEAT_HEIGHT - top_chamfer_height
top_start_r = BASE_RADIUS - slope * top_start_z
top_face_r = top_start_r - slope * COUNTERBORE_CHAMFER / normal
seat = s3d.revolve("ConicalBearingSeat", [
    (0, 0),
    (center_r, 0),
    s3d.arc(center=(center_r, center_z), r=BASE_FILLET_RADIUS, start=-90, end=tangent_angle),
    (top_start_r, top_start_z),
    (top_face_r, SEAT_HEIGHT),
    (CENTRAL_BORE_DIAMETER / 2 + COUNTERBORE_CHAMFER, SEAT_HEIGHT),
    (CENTRAL_BORE_DIAMETER / 2, SEAT_HEIGHT - COUNTERBORE_CHAMFER),
    (CENTRAL_BORE_DIAMETER / 2, 0),
], angle=360)