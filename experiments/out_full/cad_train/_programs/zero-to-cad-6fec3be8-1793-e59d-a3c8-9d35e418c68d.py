import sand3d as s3d
import math

BASE_WIDTH = 70.0
BASE_DEPTH = 40.0
BASE_HEIGHT = 8.0
KNOB_RADIUS = 12.0
KNOB_HEIGHT = 15.0
HEX_FLAT_DISTANCE = 10.0
HEX_DEPTH = 6.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.8
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 12.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH), BASE_HEIGHT)
s3d.fillet(base, FILLET_RADIUS, edges="side")
knob = s3d.at(s3d.cylinder("knob", KNOB_RADIUS * 2, KNOB_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, knob)
hex_radius = HEX_FLAT_DISTANCE / (2 * math.sin(math.radians(30)))
socket = s3d.extrude("socket", s3d.polygon(6, hex_radius * 2), HEX_DEPTH + CHAMFER_DISTANCE)
socket = s3d.at(socket, z=BASE_HEIGHT + KNOB_HEIGHT - HEX_DEPTH)
s3d.chamfer(socket, CHAMFER_DISTANCE, edges="top")
s3d.cut(base, socket)
holes = s3d.grid(2, 2, BASE_WIDTH - 2 * MOUNT_HOLE_OFFSET, BASE_DEPTH - 2 * MOUNT_HOLE_OFFSET)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=holes)