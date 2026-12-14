import sand3d as s3d
import math

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 2.0
RIB_LENGTH = 12.0
RIB_SPACING = 3.0
RIB_CORNER_OFFSET = 5.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 6.0
HOLE_DIAMETER = 6.0
HOLE_TRIANGLE_SIDE = 30.0
CHAMFER_SIZE = 0.8

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS - CHAMFER_SIZE)
upper = s3d.at(s3d.extrude("upper bevel", s3d.rect(PLATE_WIDTH - 2 * CHAMFER_SIZE, PLATE_HEIGHT - 2 * CHAMFER_SIZE), CHAMFER_SIZE, taper=45), z=PLATE_THICKNESS - CHAMFER_SIZE)
s3d.join(plate, upper)
rib_pitch = RIB_WIDTH + RIB_SPACING
rib_x = -PLATE_WIDTH / 2 + RIB_CORNER_OFFSET + RIB_WIDTH / 2
rib_y = -PLATE_HEIGHT / 2 + RIB_CORNER_OFFSET + RIB_WIDTH / 2
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), on=s3d.grid(1, 3, 0, rib_pitch).move(x=rib_x, y=rib_y), z=-RIB_THICKNESS)
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=[(0, HOLE_TRIANGLE_SIDE * math.sqrt(3) / 3), (-HOLE_TRIANGLE_SIDE / 2, -HOLE_TRIANGLE_SIDE * math.sqrt(3) / 6), (HOLE_TRIANGLE_SIDE / 2, -HOLE_TRIANGLE_SIDE * math.sqrt(3) / 6)])
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS + 2 * CHAMFER_SIZE, on=s3d.Frame((0, 0, PLATE_THICKNESS)))