import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
THICKNESS = 12.0
HUB_HEIGHT = THICKNESS * 0.6
HOLE_DIAMETER = 6.0
HOLE_DEPTH = THICKNESS * 0.8
NUM_HOLES = 8
CHAMFER_ANGLE_DEG = 30.0
CHAMFER_WIDTH = THICKNESS * math.tan(math.radians(CHAMFER_ANGLE_DEG))
RIB_WIDTH = 10.0
RIB_THICKNESS = 4.0
RIB_OFFSET = OUTER_DIAMETER / 2 - RIB_WIDTH / 2 - 5
HOLE_RADIUS = INNER_DIAMETER / 2 + (OUTER_DIAMETER / 2 - INNER_DIAMETER / 2) / 2

base = s3d.cylinder("Flange", OUTER_DIAMETER, THICKNESS)
hub = s3d.cylinder("Hub", INNER_DIAMETER, HUB_HEIGHT)
s3d.join(base, hub)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(NUM_HOLES, HOLE_RADIUS).move(z=THICKNESS))
ribs = s3d.at(s3d.box("Underside rib", RIB_WIDTH, RIB_THICKNESS, THICKNESS / 2), on=[s3d.Frame((RIB_OFFSET, 0, -THICKNESS / 2)), s3d.Frame((-RIB_OFFSET, 0, -THICKNESS / 2)), s3d.Frame((0, RIB_OFFSET, -THICKNESS / 2)), s3d.Frame((0, -RIB_OFFSET, -THICKNESS / 2))])
s3d.join(base, ribs)
cutter = s3d.at(s3d.box("Angled rim cutter", CHAMFER_WIDTH * 2, CHAMFER_WIDTH, THICKNESS), x=OUTER_DIAMETER / 2 - CHAMFER_WIDTH / 2 * math.cos(math.radians(CHAMFER_ANGLE_DEG)), z=THICKNESS / 2, ry=-CHAMFER_ANGLE_DEG)
s3d.cut(base, cutter)