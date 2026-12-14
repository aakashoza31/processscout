import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 10.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 5.0
HOLE_SPACING = 10.0
HOLE_LINE_OFFSET = 15.0
CENTRAL_POCKET_DIAMETER = 30.0
CENTRAL_POCKET_DEPTH = 3.0
RIB_WIDTH = 10.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 2.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 4.0
SLOT_OFFSET = 5.0

outline = s3d.poly([
    (-PLATE_WIDTH / 2, -PLATE_DEPTH / 2),
    (PLATE_WIDTH / 2, -PLATE_DEPTH / 2),
    (PLATE_WIDTH / 2, PLATE_DEPTH / 2),
    (TAB_WIDTH / 2, PLATE_DEPTH / 2),
    (TAB_WIDTH / 2, PLATE_DEPTH / 2 + TAB_HEIGHT),
    (-TAB_WIDTH / 2, PLATE_DEPTH / 2 + TAB_HEIGHT),
    (-TAB_WIDTH / 2, PLATE_DEPTH / 2),
    (-PLATE_WIDTH / 2, PLATE_DEPTH / 2),
], fillet=FILLET_RADIUS)
plate = s3d.extrude("Parametric plate", outline, PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(CENTRAL_POCKET_DIAMETER), depth=CENTRAL_POCKET_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(8, 1, HOLE_SPACING).move(y=-HOLE_LINE_OFFSET).offset(PLATE_THICKNESS))
rib = s3d.at(s3d.box("Bottom rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=-PLATE_WIDTH / 4, z=-RIB_HEIGHT)
s3d.join(plate, rib)
slot_x = PLATE_WIDTH / 2 - SLOT_OFFSET
slot = s3d.at(s3d.extrude("Slot cutter", s3d.slot(SLOT_WIDTH, SLOT_HEIGHT), PLATE_THICKNESS + RIB_HEIGHT + 2), x=slot_x, z=-RIB_HEIGHT - 1)
s3d.cut(plate, slot)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")