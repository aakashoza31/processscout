import sand3d as s3d
import math

BASE_DIAMETER = 80.0
BASE_THICKNESS = 10.0
HUB_DIAMETER = 40.0
HUB_LENGTH = 20.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 8.0
GROOVE_OFFSET = 8.0
BOLT_HOLE_DIA = 5.0
BOLT_HOLE_RADIUS = 30.0
NUM_BOLT_HOLES = 4
ALLEN_KEY_FLAT = 4.0
ALLEN_KEY_DEPTH = 5.0
ALLEN_KEY_OFFSET = 12.0
CHAMFER_DISTANCE = 0.8

base = s3d.cylinder("Pulley", BASE_DIAMETER, BASE_THICKNESS)
hub = s3d.revolve("Hub", [(0, 0), (HUB_DIAMETER / 2, 0), (HUB_DIAMETER / 2, HUB_LENGTH - CHAMFER_DISTANCE), (HUB_DIAMETER / 2 - CHAMFER_DISTANCE, HUB_LENGTH), (0, HUB_LENGTH)])
hub = s3d.at(hub, z=BASE_THICKNESS)
s3d.join(base, hub)
s3d.hole(base, BOLT_HOLE_DIA, on=s3d.ring(NUM_BOLT_HOLES, BOLT_HOLE_RADIUS))
hex_radius = ALLEN_KEY_FLAT / math.sqrt(3.0) / 2
socket = s3d.extrude("Allen socket cutter", s3d.polygon(6, hex_radius * 2), ALLEN_KEY_DEPTH)
socket = s3d.at(socket, x=0, y=BASE_DIAMETER / 2 - ALLEN_KEY_OFFSET, z=BASE_THICKNESS / 2, ry=90)
s3d.cut(base, socket)