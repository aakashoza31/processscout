import sand3d as s3d
LENGTH = 80.0
WIDTH = 20.0
THICKNESS = 5.0
FILLET_RADIUS = 4.0
HOLE_DIAMETER = 6.0
HOLE_ROWS = 2
HOLE_COLS = 2
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 10.0
HOLE_OFFSET_X = -15.0
HOLE_OFFSET_Y = -5.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 6.0
RIB_DEPTH = 1.5
RIB_WIDTH = 5.0
RIB_SPACING = 15.0
part = s3d.extrude("Part", s3d.rect(LENGTH, WIDTH, r=FILLET_RADIUS), THICKNESS)
slot = s3d.extrude("slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS * 3)
s3d.cut(part, s3d.at(slot, z=-THICKNESS))
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=HOLE_OFFSET_X + HOLE_SPACING_X / 2, y=HOLE_OFFSET_Y + HOLE_SPACING_Y / 2))
recess = s3d.extrude("recess tool", s3d.rect(RIB_WIDTH, RIB_DEPTH), RIB_DEPTH + THICKNESS / 1000)
s3d.cut(part, s3d.at(recess, on=s3d.grid(5, 1, RIB_SPACING).move(x=5)))