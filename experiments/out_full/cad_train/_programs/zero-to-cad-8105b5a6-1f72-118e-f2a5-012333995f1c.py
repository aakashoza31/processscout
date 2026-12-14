import sand3d as s3d
import math
OUTER_DIAMETER = 30.0
SHELL_THICKNESS = 2.0
TOTAL_LENGTH = 60.0
BEVEL_ANGLE = 30.0
TAP_DIAMETER = 6.0
TAP_DEPTH = 15.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 2.0
MOUNTING_HOLE_DIAMETER = 3.0
MOUNTING_HOLE_COUNT = 4
MOUNTING_HOLE_RADIUS = 12.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - SHELL_THICKNESS
bevel_height = outer_radius * math.tan(math.radians(BEVEL_ANGLE))
shell = s3d.revolve("shell", [(outer_radius, 0), (outer_radius, TOTAL_LENGTH - bevel_height), (inner_radius, TOTAL_LENGTH), (inner_radius, 0)])
s3d.transform(shell, x=-1)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=outer_radius, z=0)
s3d.join(shell, rib)