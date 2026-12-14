import sand3d as s3d
import math
PLATE_SPAN = 80.0
ARM_WIDTH = 20.0
ARM_LENGTH = 60.0
PLATE_THICKNESS = 8.0
CENTRAL_RECESS_WIDTH = 30.0
CENTRAL_RECESS_HEIGHT = 30.0
RECESS_DEPTH = 3.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = CENTRAL_RECESS_WIDTH / 2 - 5.0
DOVETAIL_ANGLE = 30.0
SLOT_LENGTH = ARM_LENGTH - ARM_WIDTH / 2 - 5.0
SLOT_BASE_WIDTH = 10.0
SLOT_DEPTH = PLATE_THICKNESS
SLOT_OUTER_WIDTH = SLOT_BASE_WIDTH + 2 * SLOT_DEPTH * math.tan(math.radians(DOVETAIL_ANGLE / 2))
CHAMFER_DISTANCE = 2.0
RIB_WIDTH = 5.0
RIB_LENGTH = ARM_LENGTH - ARM_WIDTH
RIB_OFFSET = ARM_WIDTH / 2 + RIB_WIDTH / 2
RIB_HEIGHT = 2.0

horizontal = s3d.extrude("horizontal arm", s3d.rect(ARM_LENGTH * 2, ARM_WIDTH), PLATE_THICKNESS)
vertical = s3d.extrude("vertical arm", s3d.rect(ARM_WIDTH, ARM_LENGTH * 2), PLATE_THICKNESS)
plate = s3d.join(horizontal, vertical)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")
recess = s3d.poly([(-CENTRAL_RECESS_WIDTH / 2, -CENTRAL_RECESS_HEIGHT / 2), (CENTRAL_RECESS_WIDTH / 2, -CENTRAL_RECESS_HEIGHT / 2), (CENTRAL_RECESS_WIDTH / 2, CENTRAL_RECESS_HEIGHT / 2), (-CENTRAL_RECESS_WIDTH / 2, CENTRAL_RECESS_HEIGHT / 2)], chamfer=CHAMFER_DISTANCE)
s3d.pocket(plate, recess, depth=RECESS_DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_OFFSET * 2, HOLE_OFFSET * 2))
slot_profile = s3d.poly([(0, -SLOT_BASE_WIDTH / 2), (SLOT_LENGTH, -SLOT_OUTER_WIDTH / 2), (SLOT_LENGTH, SLOT_OUTER_WIDTH / 2), (0, SLOT_BASE_WIDTH / 2)])
slot = s3d.extrude("dovetail slot", slot_profile, PLATE_THICKNESS + 1.0)
slots = [s3d.at(s3d.copy(slot), x=ARM_WIDTH / 2), s3d.at(s3d.copy(slot), x=-ARM_WIDTH / 2, rz=180), s3d.at(s3d.copy(slot), y=ARM_WIDTH / 2, rz=90), s3d.at(s3d.copy(slot), y=-ARM_WIDTH / 2, rz=-90)]
s3d.delete(slot)
s3d.cut(plate, *slots)
rib = s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_HEIGHT)
ribs = s3d.at(s3d.copy(rib), z=PLATE_THICKNESS / 2, on=s3d.grid(2, 1, RIB_OFFSET * 2))
rib_y = s3d.at(rib, z=PLATE_THICKNESS / 2, on=s3d.grid(1, 2, 0, RIB_OFFSET * 2))
s3d.join(plate, ribs, rib_y)