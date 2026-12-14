import sand3d as s3d
import math
OUTER_X_RADIUS = 45.0
OUTER_Y_RADIUS = 30.0
PLATE_THICKNESS = 5.0
CENTRAL_HOLE_DIAMETER = 12.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 28.0
SLOT_ANGLE_DEG = 45.0
CHAMFER_DISTANCE = 0.8
RIB_WIDTH = 3.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 2.0
RIB_SPACING = 12.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_COUNT = 4
MOUNTING_HOLE_OFFSET = OUTER_X_RADIUS - 6.0
plate = s3d.extrude("base_plate", s3d.ellipse(OUTER_X_RADIUS * 2, OUTER_Y_RADIUS * 2), PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
slot = s3d.extrude("slot_tool", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 2)
s3d.at(slot, z=-PLATE_THICKNESS / 2)
s3d.cut(plate, s3d.transform(s3d.copy(slot), rz=SLOT_ANGLE_DEG), s3d.transform(s3d.copy(slot), rz=-SLOT_ANGLE_DEG))
s3d.delete(slot)
s3d.hole(plate, MOUNTING_HOLE_DIAMETER, on=s3d.ring(MOUNTING_HOLE_COUNT, MOUNTING_HOLE_OFFSET))
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
rib_copy = s3d.copy(rib)
inner = s3d.grid(3, 4, RIB_SPACING, RIB_SPACING).move(x=3, z=PLATE_THICKNESS)
outer = s3d.grid(2, 2, 4 * RIB_SPACING, RIB_SPACING).move(x=3, z=PLATE_THICKNESS)
s3d.join(plate, s3d.at(rib, on=inner), s3d.at(rib_copy, on=outer))