import sand3d as s3d
import math
OUTER_DIAMETER = 100
PLATE_THICKNESS = 5
CENTRAL_HOLE_DIA = 20
SLOT_WIDTH = 8
SLOT_LENGTH = 12
SLOT_COUNT = 12
CHAMFER_ANGLE_DEG = 30
CHAMFER_DISTANCE = PLATE_THICKNESS * math.tan(math.radians(CHAMFER_ANGLE_DEG))
RIB_WIDTH = 6
RIB_COUNT = 4
RIB_RADIUS = OUTER_DIAMETER / 2 - 15
plate = s3d.cylinder("Plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIA)
slots = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH, chamfer=CHAMFER_DISTANCE), 3 * PLATE_THICKNESS)
slots = s3d.at(slots, on=s3d.ring(SLOT_COUNT, OUTER_DIAMETER / 2 - SLOT_LENGTH / 2).turn(rz=90))
s3d.cut(plate, slots)
ribs = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
ribs = s3d.at(ribs, on=s3d.ring(RIB_COUNT, RIB_RADIUS), z=-PLATE_THICKNESS)
s3d.join(plate, ribs)