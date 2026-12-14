import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 6.0
WALL_THICKNESS = 3.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
PILOT_HOLE_DIA = 4.0
MOUNTING_HOLE_DIA = 5.0
MOUNTING_SPACING_X = 50.0
MOUNTING_SPACING_Y = 20.0
RIB_CROSS_WIDTH = 6.0
RIB_SPACING = 12.0
RIB_HEIGHT = 4.0
CHAMFER_DIST = 0.8

base = s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH, chamfer=CHAMFER_DIST), BRACKET_THICKNESS)
slot = s3d.extrude("slot tool", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), BRACKET_THICKNESS)
slot = s3d.at(slot, x=-BRACKET_LENGTH / 2 + 15.0)
s3d.cut(base, slot)
s3d.hole(base, PILOT_HOLE_DIA)
s3d.hole(base, MOUNTING_HOLE_DIA, on=s3d.grid(2, 2, MOUNTING_SPACING_X, MOUNTING_SPACING_Y))
rib_depth = BRACKET_WIDTH - 2 * WALL_THICKNESS
rib_count = int((BRACKET_LENGTH - 2 * WALL_THICKNESS) / RIB_SPACING) + 1
rib_start = -BRACKET_LENGTH / 2 + WALL_THICKNESS
rib_mean = rib_start + (rib_count - 1) * RIB_SPACING / 2
ribs = s3d.at(s3d.box("rib", RIB_CROSS_WIDTH, rib_depth, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=rib_mean))
s3d.join(base, ribs)
