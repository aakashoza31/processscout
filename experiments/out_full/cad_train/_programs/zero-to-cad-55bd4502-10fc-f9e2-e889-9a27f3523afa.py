import sand3d as s3d
import math

CAP_WIDTH = 80.0
CAP_HEIGHT = 60.0
MATERIAL_THICKNESS = 4.0
FILLET_RADIUS = 3.0
SLOT_WIDTH = 10.0
SLOT_ANGLE = 45.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET = 12.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0

slot_length = math.sqrt(CAP_WIDTH**2 + CAP_HEIGHT**2) + 10
plate = s3d.extrude("base_plate", s3d.rect(CAP_WIDTH, CAP_HEIGHT, r=FILLET_RADIUS), MATERIAL_THICKNESS)
slot = s3d.at(s3d.extrude("diagonal_slot", s3d.rect(SLOT_WIDTH, slot_length), MATERIAL_THICKNESS * 2), rz=SLOT_ANGLE, z=-MATERIAL_THICKNESS / 2)
s3d.cut(plate, slot)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, CAP_WIDTH - 2 * HOLE_OFFSET, CAP_HEIGHT - 2 * HOLE_OFFSET))
rib_h = s3d.at(s3d.box("horizontal_rib", CAP_WIDTH - 2 * HOLE_OFFSET, RIB_WIDTH, RIB_THICKNESS), z=MATERIAL_THICKNESS - RIB_THICKNESS)
rib_v = s3d.at(s3d.box("vertical_rib", RIB_WIDTH, CAP_HEIGHT - 2 * HOLE_OFFSET, RIB_THICKNESS), z=MATERIAL_THICKNESS - RIB_THICKNESS)
s3d.join(plate, rib_h, rib_v)