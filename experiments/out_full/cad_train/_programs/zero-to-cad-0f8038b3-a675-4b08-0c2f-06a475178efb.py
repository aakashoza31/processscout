import sand3d as s3d
import math

BODY_DIAMETER = 60.0
BODY_HEIGHT = 20.0
SHOULDER_WIDTH = 8.0
SHOULDER_HEIGHT = 5.0
SOCKET_DIAMETER = 30.0
SOCKET_DEPTH = 8.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 6.0
SLOT_LENGTH = 25.0
SLOT_DEPTH = 2.0
HOLE_DIAMETER = 3.0
WALL_THICKNESS = 2.0

socket_flat_y = SOCKET_DIAMETER / 4 - SOCKET_DEPTH / 2
socket_radius = SOCKET_DIAMETER / 2
socket_angle = 180 - math.degrees(math.asin(socket_flat_y / socket_radius))
socket_chord_x = (socket_radius**2 - socket_flat_y**2)**0.5
body = s3d.cylinder("Body", BODY_DIAMETER, BODY_HEIGHT)
socket_profile = s3d.poly([s3d.arc(center=(0, 0), r=socket_radius, start=180-socket_angle, end=360+socket_angle), (socket_chord_x, socket_flat_y), (-socket_chord_x, socket_flat_y)])
socket_tool = s3d.at(s3d.extrude("Socket cutter", socket_profile, SOCKET_DEPTH), z=BODY_HEIGHT-SOCKET_DEPTH)
s3d.cut(body, socket_tool)
slot_cutter_length = SLOT_LENGTH + 1.0
slot_tool = s3d.at(s3d.box("Side slot", slot_cutter_length, SLOT_WIDTH, SLOT_DEPTH), x=BODY_DIAMETER/2-slot_cutter_length/2, z=BODY_HEIGHT/2-SLOT_DEPTH/2)
s3d.cut(body, slot_tool)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(4, BODY_DIAMETER/2-WALL_THICKNESS))