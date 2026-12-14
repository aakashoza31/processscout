import sand3d as s3d
import math
HEX_FLAT_TO_FLAT = 80.0
BASE_THICKNESS = 10.0
RIB_RADIUS = 12.0
RIB_HEIGHT = 5.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_DEPTH = 3.0
BOLT_HOLE_DIAMETER = 6.0
HOLE_DISTANCE_FROM_CENTER = 30.0
CHAMFER_DISTANCE = 2.0
HEX_RADIUS = HEX_FLAT_TO_FLAT / (2 * math.cos(math.radians(30)))
HEX_DIAMETER = HEX_RADIUS
HEX_VERTEX_RADIUS = HEX_DIAMETER / 2
STIFFENER_WIDTH = 5.0
base = s3d.extrude("Base", s3d.polygon(6, HEX_DIAMETER), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE)
rib = s3d.at(s3d.cylinder("Central rib", RIB_RADIUS * 2, RIB_HEIGHT), z=BASE_THICKNESS)
stiffener_x = s3d.at(s3d.box("Stiffener X", RIB_RADIUS * 2, STIFFENER_WIDTH, RIB_HEIGHT), z=BASE_THICKNESS)
stiffener_y = s3d.at(s3d.box("Stiffener Y", STIFFENER_WIDTH, RIB_RADIUS * 2, RIB_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, rib, stiffener_x, stiffener_y)