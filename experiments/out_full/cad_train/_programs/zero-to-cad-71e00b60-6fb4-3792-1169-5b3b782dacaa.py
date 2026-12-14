import sand3d as s3d
import math

OUTER_RADIUS = 45.0
INNER_RADIUS = 10.0
PLATE_THICKNESS = 8.0
RECESS_RADIUS = 30.0
RECESS_DEPTH = 2.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 82.0
HOLE_PATTERN_RADIUS = 30.0
NUM_HOLES = 6
FILLET_RADIUS = 0.8
CHAMFER_DISTANCE = 0.5
RIB_WIDTH = 10.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 2.0

hole_radius = HOLE_DIAMETER / 2
countersink_radius = COUNTERSINK_DIAMETER / 2
countersink_depth = (countersink_radius - hole_radius) / math.tan(math.radians(COUNTERSINK_ANGLE / 2))
plate = s3d.cylinder("plate", OUTER_RADIUS * 2, PLATE_THICKNESS)
s3d.hole(plate, INNER_RADIUS * 2)
recess_tool = s3d.at(s3d.cylinder("recess tool", RECESS_RADIUS * 2, RECESS_DEPTH + 1), z=-1)
s3d.cut(plate, recess_tool)
frames = s3d.ring(NUM_HOLES, HOLE_PATTERN_RADIUS)
s3d.hole(plate, HOLE_DIAMETER, on=frames)
cone_tool = s3d.at(s3d.cone("countersink tool", HOLE_DIAMETER, countersink_depth + 1, d2=COUNTERSINK_DIAMETER), z=PLATE_THICKNESS - (countersink_depth - 1) / 2)
s3d.cut(plate, s3d.at(cone_tool, on=frames))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=-OUTER_RADIUS / 2, z=PLATE_THICKNESS)
s3d.join(plate, rib)
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=30)