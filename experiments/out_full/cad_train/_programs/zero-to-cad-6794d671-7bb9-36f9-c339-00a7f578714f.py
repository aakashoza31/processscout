import sand3d as s3d
import math

WIDTH = 80.0
DEPTH = 80.0
HEIGHT = 10.0
CORNER_RADIUS = 8.0
CHAMFER = 1.0
HEX_FLAT_TO_FLAT = 12.0
HEX_DEPTH = 4.0
CLEARANCE_HOLE_DIAMETER = 4.0
HOLE_CIRCLE_RADIUS = 30.0
NUM_HOLES = 6

base = s3d.extrude("XMountSocket", s3d.rect(WIDTH, DEPTH, r=CORNER_RADIUS), HEIGHT, taper=math.degrees(math.atan(CHAMFER / HEIGHT)))
s3d.hole(base, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(NUM_HOLES, HOLE_CIRCLE_RADIUS))
hex_socket = s3d.extrude("hex socket cutter", s3d.polygon(6, HEX_FLAT_TO_FLAT * 2 / math.sqrt(3)), HEX_DEPTH)
s3d.at(hex_socket, z=HEIGHT - HEX_DEPTH)
s3d.cut(base, hex_socket)