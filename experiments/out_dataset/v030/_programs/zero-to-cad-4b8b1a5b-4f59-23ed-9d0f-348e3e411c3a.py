import sand3d as s3d
import math

OUTER_DIAMETER = 60
INNER_DIAMETER = 30
COLLAR_THICKNESS = 12
RIB_HEIGHT = 4
RIB_WIDTH = 6
RIB_BASE_Z = 4
SCREW_HOLE_DIAMETER = 5
SCREW_HEAD_DIAMETER = 9
SCREW_HEAD_ANGLE = 82
FILLET_SIZE = 0.8
TAB_WIDTH = 15
TAB_HEIGHT = 5
TAB_THICKNESS = 3
TAB_OFFSET = (OUTER_DIAMETER / 2) - 2

collar = s3d.revolve("Collar", [(0, 0), (OUTER_DIAMETER / 2, 0), (OUTER_DIAMETER / 2, COLLAR_THICKNESS), (INNER_DIAMETER / 2 + RIB_HEIGHT, COLLAR_THICKNESS), (INNER_DIAMETER / 2 + RIB_HEIGHT, RIB_BASE_Z + RIB_WIDTH), (INNER_DIAMETER / 2, RIB_BASE_Z + RIB_WIDTH), (INNER_DIAMETER / 2, RIB_BASE_Z), (INNER_DIAMETER / 2, 0)])
wall_thickness = (OUTER_DIAMETER - INNER_DIAMETER) / 2
hole_z = COLLAR_THICKNESS / 2
sink_depth = ((SCREW_HEAD_DIAMETER - SCREW_HOLE_DIAMETER) / 2) / math.tan(math.radians(SCREW_HEAD_ANGLE / 2))
radial_hole = s3d.at(s3d.cylinder("radial hole tool", SCREW_HOLE_DIAMETER, wall_thickness + 2 * FILLET_SIZE), x=(OUTER_DIAMETER / 2) - wall_thickness / 2, y=0, z=hole_z, ry=90)
s3d.cut(collar, radial_hole)
sink = s3d.at(s3d.cone("countersink tool", SCREW_HEAD_DIAMETER, sink_depth, d2=SCREW_HOLE_DIAMETER), x=OUTER_DIAMETER / 2 - sink_depth / 2, y=0, z=hole_z, ry=90)
s3d.cut(collar, sink)
s3d.soften(collar, FILLET_SIZE)
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), x=TAB_OFFSET, z=COLLAR_THICKNESS)
s3d.join(collar, tab)