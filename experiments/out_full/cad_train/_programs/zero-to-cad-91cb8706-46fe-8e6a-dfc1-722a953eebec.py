import sand3d as s3d
import math

OUTER_DIA = 60.0
INNER_DIA = 12.0
PLATE_THICKNESS = 8.0
RIM_EXTRA_WIDTH = 4.0
RIM_HEIGHT = 2.0
COUNTERSINK_DIA = 20.0
COUNTERSINK_ANGLE = 82.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_OFFSET = (OUTER_DIA / 2) - 6.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_LENGTH = (OUTER_DIA - INNER_DIA) / 2 - RIB_WIDTH / 2
CHAMFER_SIZE = 0.5

outer_radius = OUTER_DIA / 2
inner_radius = INNER_DIA / 2
rim_radius = outer_radius + RIM_EXTRA_WIDTH
countersink_radius = COUNTERSINK_DIA / 2
countersink_depth = (countersink_radius - inner_radius) / math.tan(math.radians(COUNTERSINK_ANGLE) / 2)
plate = s3d.extrude("plate", s3d.circle(OUTER_DIA), PLATE_THICKNESS)
rim = s3d.extrude("rim", s3d.circle(2 * rim_radius), RIM_HEIGHT)
s3d.join(plate, rim)
s3d.hole(plate, INNER_DIA)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_OFFSET))
s3d.cut(plate, s3d.at(s3d.cone("countersink", INNER_DIA, countersink_depth, d2=COUNTERSINK_DIA), z=PLATE_THICKNESS-countersink_depth))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=inner_radius + RIB_LENGTH/2 + RIB_WIDTH/2, z=PLATE_THICKNESS/2)
s3d.join(plate, s3d.at(ribs, on=s3d.ring(4, 0)))
s3d.chamfer(plate, CHAMFER_SIZE, edges="all", angle=30)
