import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
MARGIN = 10.0
L_CUT_THICK = 10.0
L_CUT_WIDTH = 30.0
L_CUT_DEPTH = 20.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_X = 15.0
HOLE_OFFSET_Y = 20.0
BLIND_HOLE_DEPTH = 4.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING_X = 60.0
MOUNT_HOLE_SPACING_Y = 40.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 5.0
RIB_SPACING = 12.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
notch_vertical = s3d.at(s3d.extrude("Vertical notch cutter", s3d.rect(L_CUT_THICK, L_CUT_DEPTH), PLATE_THICKNESS + 2), x=PLATE_LENGTH / 2 - MARGIN - L_CUT_THICK / 2, y=PLATE_WIDTH / 2 - MARGIN - L_CUT_DEPTH / 2, z=-1)
notch_horizontal = s3d.at(s3d.extrude("Horizontal notch cutter", s3d.rect(L_CUT_WIDTH, L_CUT_THICK), PLATE_THICKNESS + 2), x=PLATE_LENGTH / 2 - MARGIN - L_CUT_WIDTH / 2, y=PLATE_WIDTH / 2 - MARGIN - L_CUT_THICK / 2, z=-1)
s3d.cut(plate, notch_vertical, notch_horizontal)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side", angle=45)
s3d.hole(plate, HOLE_DIAMETER, on=( -PLATE_LENGTH / 2 + HOLE_OFFSET_X, -PLATE_WIDTH / 2 + HOLE_OFFSET_Y), depth=BLIND_HOLE_DEPTH)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y).move(x=-(PLATE_LENGTH-MOUNT_HOLE_SPACING_X)/2, y=-(PLATE_WIDTH-MOUNT_HOLE_SPACING_Y)/2))
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, PLATE_WIDTH - 2 * RIB_SPACING), RIB_HEIGHT), on=s3d.grid(5, 1, RIB_SPACING), z=PLATE_THICKNESS)
s3d.join(plate, ribs)