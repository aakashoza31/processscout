import sand3d as s3d
import math
STRIP_LENGTH = 80.0
STRIP_WIDTH = 25.0
STRIP_THICKNESS = 5.0
END_RADIUS = STRIP_WIDTH / 2.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 12.0
HOLE_ROW_OFFSET = 6.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0
DRAFT_ANGLE = 2.0
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 3.0
plate = s3d.extrude("plate", s3d.slot(STRIP_LENGTH, STRIP_WIDTH), STRIP_THICKNESS, taper=DRAFT_ANGLE)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, STRIP_LENGTH - 2 * END_RADIUS, RIB_HEIGHT), z=STRIP_THICKNESS/2)
s3d.join(plate, rib)
# staggered perforations, including the end columns
s3d.hole(plate, HOLE_DIAMETER, on=[(-21, -3), (-9, 3), (3, -3), (15, 3), (27, -3)])
px = STRIP_LENGTH/2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIAMETER/2
py = STRIP_WIDTH/2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIAMETER/2
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[(px,py),(-px,py),(-px,-py),(px,-py)])
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side", angle=45)