import sand3d as s3d
import math
OUTER_FLAT_TO_FLAT = 100.0
PLATE_THICKNESS = 8.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 6.0
CENTRAL_HOLE_DIA = 30.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_RADIUS = 35.0
MOUNT_HOLE_COUNT = 6
EDGE_CHAMFER = 1.0
OUTER_DIA = OUTER_FLAT_TO_FLAT * 2.0 / math.sqrt(3.0)
INNER_RIB_DIA = OUTER_DIA - 2.0 * RIB_OFFSET
base = s3d.extrude("base", s3d.polygon(6, OUTER_DIA), PLATE_THICKNESS)
rib = s3d.at(s3d.extrude("rib", s3d.polygon(6, INNER_RIB_DIA), RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, CENTRAL_HOLE_DIA)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
s3d.chamfer(base, EDGE_CHAMFER, edges="side")