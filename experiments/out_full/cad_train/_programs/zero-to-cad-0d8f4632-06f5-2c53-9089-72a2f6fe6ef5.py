import sand3d as s3d
import math

LENGTH = 80.0
WIDTH = 30.0
THICKNESS = 5.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 6.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 3.0
CHAMFER_ANGLE = 20.0
HOLE_DIA = 5.0
HOLE_OFFSET = 5.0

chamfer_dist = THICKNESS * math.tan(math.radians(CHAMFER_ANGLE))
base = s3d.extrude("plate", s3d.rect(LENGTH, WIDTH, chamfer=chamfer_dist), THICKNESS)
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, chamfer=chamfer_dist), THICKNESS)
s3d.at(slot, x=0, y=0, z=RIB_HEIGHT - THICKNESS)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIA, on=s3d.grid(2, 1, LENGTH - 2 * HOLE_OFFSET))