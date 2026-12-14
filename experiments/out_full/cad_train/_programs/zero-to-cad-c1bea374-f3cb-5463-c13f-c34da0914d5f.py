import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
CHAMFER_DIST = 2.0
CUTOUT_DEPTH = 30.0
CUTOUT_WIDTH = 20.0
RIB_LENGTH = 30.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 3.0
SLOT_LENGTH = 15.0
SLOT_WIDTH = 5.0
SLOT_EDGE_MARGIN = 10.0
SLOT_SPACING_X = 30.0
CORNER_HOLE_OFFSET = 15.0
CORNER_HOLE_DIA = 5.0
CORNER_HOLE_DEPTH = 4.0
CSK_ANGLE = 82.0

plate = s3d.extrude("BasePlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DIST), PLATE_THICKNESS)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib)
vertical_x = -PLATE_LENGTH / 2 + CUTOUT_DEPTH / 2
vertical_y = -PLATE_WIDTH / 2 + CUTOUT_WIDTH / 2
horizontal_x = -PLATE_LENGTH / 2 + CUTOUT_WIDTH / 2
horizontal_y = -PLATE_WIDTH / 2 + CUTOUT_DEPTH / 2
cutters = s3d.at(s3d.extrude("L cutout", s3d.rect(CUTOUT_DEPTH, CUTOUT_WIDTH), 3 * PLATE_THICKNESS), x=vertical_x, y=vertical_y, z=-PLATE_THICKNESS)
other = s3d.at(s3d.extrude("L cutout arm", s3d.rect(CUTOUT_WIDTH, CUTOUT_DEPTH), 3 * PLATE_THICKNESS), x=horizontal_x, y=horizontal_y, z=-PLATE_THICKNESS)
s3d.cut(plate, cutters, other)
slot_y = PLATE_WIDTH / 2 - SLOT_EDGE_MARGIN - SLOT_WIDTH / 2
slot_frames = s3d.grid(2, 2, SLOT_SPACING_X, 2 * slot_y)
slot_tool = s3d.at(s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), 3 * PLATE_THICKNESS), z=-PLATE_THICKNESS)
s3d.cut(plate, s3d.at(slot_tool, on=slot_frames))
hole_frames = s3d.grid(2, 2, PLATE_LENGTH - 2 * CORNER_HOLE_OFFSET, PLATE_WIDTH - 2 * CORNER_HOLE_OFFSET)
s3d.hole(plate, CORNER_HOLE_DIA, depth=CORNER_HOLE_DEPTH, csk=(CORNER_HOLE_DEPTH, CSK_ANGLE), on=hole_frames)
