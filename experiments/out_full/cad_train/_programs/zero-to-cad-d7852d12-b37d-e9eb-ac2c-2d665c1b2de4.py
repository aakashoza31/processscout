import sand3d as s3d
import math
OUTER_DIAMETER = 60.0
INNER_DIAMETER = 30.0
COLLAR_LENGTH = 20.0
FILLET_RADIUS = 0.75
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 20.0
collar = s3d.tube("collar", OUTER_DIAMETER, INNER_DIAMETER, COLLAR_LENGTH)
groove = s3d.tube("groove_tool", OUTER_DIAMETER - 2 * GROOVE_DEPTH, 0, GROOVE_WIDTH)
groove = s3d.at(groove, z=(COLLAR_LENGTH - GROOVE_WIDTH) / 2)
s3d.cut(collar, groove)
s3d.fillet(collar, FILLET_RADIUS, edges="all")
s3d.hole(collar, MOUNT_HOLE_DIA, depth=COLLAR_LENGTH, on=s3d.ring(4, MOUNT_HOLE_OFFSET))