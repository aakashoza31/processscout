import sand3d as s3d
import math
OUTER_DIAMETER = 80
INNER_DIAMETER = 30
THICKNESS = 20
SHOULDER_STEP_HEIGHT = 8
SHOULDER_STEP_DIAMETER = 45
CHAMFER_SIZE = 2
HOLE_DIAMETER = 6
SLOT_WIDTH = 4
SLOT_HEIGHT = 10
SLOT_COUNT = 4
HEX_SOCKET_FLAT = 5
HEX_SOCKET_DEPTH = 6
RIB_THICKNESS = 3

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
wall_thickness = outer_radius - inner_radius
hole_offset = inner_radius + wall_thickness / 2
rib_length = outer_radius - inner_radius
hex_circum_dia = HEX_SOCKET_FLAT / math.cos(math.radians(30))
hex_center_y = outer_radius - 5

body = s3d.at(s3d.extrude("body", s3d.circle(OUTER_DIAMETER), THICKNESS - CHAMFER_SIZE), z=CHAMFER_SIZE)
rim = s3d.cone("lower rim", OUTER_DIAMETER - 2 * CHAMFER_SIZE, CHAMFER_SIZE, d2=OUTER_DIAMETER)
s3d.join(body, rim)
s3d.hole(body, INNER_DIAMETER)
s3d.hole(body, SHOULDER_STEP_DIAMETER, depth=SHOULDER_STEP_HEIGHT, on=s3d.Frame((0, 0, THICKNESS)))
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(4, hole_offset))
hex_socket = s3d.at(s3d.extrude("hex socket", s3d.polygon(6, HEX_SOCKET_FLAT / math.cos(math.radians(30))), HEX_SOCKET_DEPTH), x=0, y=hex_center_y, z=THICKNESS-HEX_SOCKET_DEPTH)
s3d.cut(body, hex_socket)
rib = s3d.at(s3d.box("internal rib", rib_length, RIB_THICKNESS, THICKNESS), x=inner_radius + rib_length/2)
s3d.join(body, rib)