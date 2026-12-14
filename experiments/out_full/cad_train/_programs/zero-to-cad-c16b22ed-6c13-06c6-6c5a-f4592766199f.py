import sand3d as s3d

PLATE_WIDTH = 100
PLATE_DEPTH = 80
PLATE_THICKNESS = 5
INNER_CUT_WIDTH = PLATE_WIDTH * 0.6
INNER_CUT_DEPTH = PLATE_DEPTH * 0.6
RIB_WIDTH = 5
RIB_SPACING = 15
RIB_HEIGHT = 8
SLOT_LENGTH = 60
SLOT_WIDTH = 5
SLOT_OFFSET_Y = 20
HOLE_DIAMETER = 6
HOLE_SPACING_X = 20
HOLE_SPACING_Y = 15
HOLE_ROWS = 3
HOLE_COLS = 4
CHAMFER_SIZE = 0.5

plate = s3d.at(s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS), z=8)
s3d.pocket(plate, s3d.rect(INNER_CUT_WIDTH, INNER_CUT_DEPTH), depth=PLATE_THICKNESS / 2, on=plate.face("top"))
rib_count = int(PLATE_WIDTH / RIB_SPACING)
rib_depth = RIB_HEIGHT + PLATE_THICKNESS / 2
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, PLATE_DEPTH, rib_depth), on=s3d.grid(rib_count, 1, RIB_SPACING), z=0)
s3d.join(plate, ribs)

def make_slot(center_y):
    return s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + RIB_HEIGHT + PLATE_THICKNESS, on=s3d.Frame((0, center_y, -5)))

s3d.cut(plate, make_slot(SLOT_OFFSET_Y), make_slot(-SLOT_OFFSET_Y))
holes = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(y=-(HOLE_ROWS - 1) * HOLE_SPACING_Y / 2)
s3d.hole(plate, HOLE_DIAMETER, on=holes)
s3d.hole(plate, HOLE_DIAMETER, on=holes.move(x=HOLE_SPACING_X / 2))
