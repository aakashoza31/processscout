import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
FLANGE_THICKNESS = 10.0
HUB_DIAMETER = 30.0
HUB_HEIGHT = 8.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_ANGLE = 82.0
FILLET_RADIUS = 1.0
CLEARANCE_HOLE_DIAMETER = 5.5
HOLE_PATTERN_DIAMETER = 60.0
RIB_WIDTH = 4.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = FLANGE_THICKNESS

countersink_radius = COUNTERSINK_DIAMETER / 2
countersink_depth = countersink_radius / math.tan(math.radians(COUNTERSINK_ANGLE / 2))
apex_radius = 0.001
flange = s3d.cylinder("flange", OUTER_DIAMETER, FLANGE_THICKNESS)
hub = s3d.at(s3d.cylinder("hub", HUB_DIAMETER, HUB_HEIGHT), z=FLANGE_THICKNESS)
part = s3d.join(flange, hub)
cone_tool = s3d.at(s3d.cone("countersink", 2 * countersink_depth, apex_radius, d2=COUNTERSINK_DIAMETER), z=FLANGE_THICKNESS + HUB_HEIGHT - countersink_depth)
part = s3d.cut(part, cone_tool)
part = s3d.chamfer(part, FILLET_RADIUS, angle=20.0)
s3d.hole(part, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(6, HOLE_PATTERN_DIAMETER / 2))
