import sand3d as s3d
import math

OUTER_DIAMETER = 60.0
WALL_THICKNESS = 5.0
CAP_THICKNESS = 10.0
CENTRAL_HOLE_DIAMETER = 20.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
CHAMFER_DISTANCE = 2.0
TAB_WIDTH = 8.0
TAB_LENGTH = 12.0
TAB_HEIGHT = 4.0
RIB_OUTER_RADIUS = 20.0
RIB_INNER_RADIUS = 15.0
RIB_HEIGHT = 6.0
COUNTERSINK_DIAMETER = 12.0
COUNTERSINK_DEPTH = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
rib_z = CAP_THICKNESS / 2 - RIB_HEIGHT / 2
wall = s3d.tube("wall", OUTER_DIAMETER, OUTER_DIAMETER - 2 * WALL_THICKNESS, CAP_THICKNESS)
s3d.chamfer(wall, CHAMFER_DISTANCE, angle=30)
rib = s3d.tube("rib", 2 * RIB_OUTER_RADIUS, 2 * RIB_INNER_RADIUS, RIB_HEIGHT)
s3d.at(rib, z=rib_z)
s3d.join(wall, rib)
tab_center_x = outer_radius - WALL_THICKNESS - TAB_LENGTH / 2
tab = s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_HEIGHT)
tab = s3d.at(tab, x=tab_center_x, z=0)
tab2 = s3d.transform(s3d.copy(tab), mirror="x")
s3d.join(wall, tab, tab2)