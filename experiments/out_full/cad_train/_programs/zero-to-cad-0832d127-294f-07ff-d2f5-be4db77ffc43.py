import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 8.0
HOLE_DIAMETER = 12.0
CSK_DIAMETER = 20.0
CSK_ANGLE = 82.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 4.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0

outer_radius = (OUTER_DIAMETER + 2 * RIB_WIDTH) / 2
total_height = PLATE_THICKNESS + RIB_HEIGHT
csk_depth = (CSK_DIAMETER - HOLE_DIAMETER) / 2 / math.tan(math.radians(CSK_ANGLE) / 2)
slot_center_x = -OUTER_DIAMETER / 2 + RIB_WIDTH + SLOT_WIDTH / 2
slot_cutter_depth = PLATE_THICKNESS + 1.0

plate = s3d.extrude("Plate", s3d.polygon(8, outer_radius * 2), total_height)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")
s3d.hole(plate, HOLE_DIAMETER, depth=total_height + 2, csk=(CSK_DIAMETER, CSK_ANGLE))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(8, OUTER_DIAMETER / 2, angle=360.0 / 8 * 7))
slot = s3d.at(s3d.box("Slot", SLOT_WIDTH, SLOT_LENGTH, slot_cutter_depth), x=slot_center_x, z=total_height - PLATE_THICKNESS - 0.5)
s3d.cut(plate, slot)