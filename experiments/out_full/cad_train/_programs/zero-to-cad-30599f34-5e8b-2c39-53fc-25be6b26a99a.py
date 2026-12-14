import sand3d as s3d
import math
PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 4.0
CHAMFER_SIZE = 0.5
POCKET_WIDTH = 30.0
POCKET_DEPTH = 20.0
POCKET_CUT_DEPTH = 2.0
SLOT_LENGTH = 12.0
SLOT_WIDTH = 4.0
SLOT_SPACING = 20.0
BOLT_SLOT_LENGTH = 60.0
BOLT_SLOT_WIDTH = 6.0
RIB_WIDTH = 6.0
RIB_DEPTH = 10.0
RIB_HEIGHT = 2.0
RIB_SPACING_X = 30.0
RIB_SPACING_Y = 25.0
plate = s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side", angle=45)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_CUT_DEPTH, on=plate.face("top"))
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS, on=s3d.grid(2, 2, SLOT_SPACING, SLOT_SPACING).move(z=PLATE_THICKNESS))
bolt_y = -PLATE_DEPTH / 2 + BOLT_SLOT_WIDTH
bolt_frame = s3d.Frame((0, bolt_y, PLATE_THICKNESS)).turn(rz=90)
s3d.pocket(plate, s3d.slot(BOLT_SLOT_LENGTH, BOLT_SLOT_WIDTH), depth=PLATE_THICKNESS, on=bolt_frame)
s3d.pocket(plate, s3d.rect(RIB_WIDTH, RIB_DEPTH), depth=RIB_HEIGHT, on=s3d.grid(2, 2, RIB_SPACING_X, RIB_SPACING_Y).move(z=0).turn(rx=180))
s3d.chamfer(plate, CHAMFER_SIZE, edges="top", angle=45)