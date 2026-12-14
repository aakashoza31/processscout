import sand3d as s3d

OUTER_DIA = 80.0
WALL_THICKNESS = 4.0
LENGTH = 70.0
BASE_THICKNESS = 8.0
FILLET_BASE = 2.0
GUIDE_WIDTH = 12.0
GUIDE_HEIGHT = 20.0
GUIDE_DEPTH = 6.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 15.0
SLOT_DEPTH = 5.0
SLOT_SPACING = 30.0
RIB_WIDTH = 15.0
RIB_HEIGHT = 25.0
RIB_THICK = 3.0
HOLE_DIA = 8.0
HOLE_COUNTERBORE_DIA = 14.0
HOLE_COUNTERBORE_DEPTH = 4.0
HOLE_OFFSET_Y = 20.0
HOLE_Z = BASE_THICKNESS + 20.0

outer_radius = OUTER_DIA / 2
inner_radius = outer_radius - WALL_THICKNESS
body = s3d.tube("housing", OUTER_DIA, OUTER_DIA - 2 * WALL_THICKNESS, LENGTH)
s3d.join(body, s3d.cylinder("base", OUTER_DIA - 2 * WALL_THICKNESS, BASE_THICKNESS))
guide = s3d.at(s3d.box("guide tool", GUIDE_DEPTH, GUIDE_WIDTH, GUIDE_HEIGHT), x=outer_radius - WALL_THICKNESS - GUIDE_DEPTH / 2, z=(LENGTH - GUIDE_HEIGHT) / 2)
s3d.cut(body, guide)
slot_a = s3d.at(s3d.box("slot A", SLOT_DEPTH, SLOT_WIDTH, SLOT_HEIGHT), x=-outer_radius + WALL_THICKNESS + SLOT_DEPTH / 2, y=-SLOT_SPACING / 2, z=BASE_THICKNESS)
slot_b = s3d.at(s3d.box("slot B", SLOT_DEPTH, SLOT_WIDTH, SLOT_HEIGHT), x=-outer_radius + WALL_THICKNESS + SLOT_DEPTH / 2, y=SLOT_SPACING / 2, z=BASE_THICKNESS)
s3d.cut(body, slot_a, slot_b)
rib = s3d.at(s3d.box("rib", RIB_THICK, RIB_WIDTH, RIB_HEIGHT), x=outer_radius - WALL_THICKNESS - RIB_THICK / 2, z=BASE_THICKNESS)
s3d.join(body, rib)
s3d.hole(body, HOLE_DIA, on=[(outer_radius - WALL_THICKNESS / 2, -HOLE_OFFSET_Y), (outer_radius - WALL_THICKNESS / 2, HOLE_OFFSET_Y)], depth=OUTER_DIA, cbore=(HOLE_COUNTERBORE_DIA, HOLE_COUNTERBORE_DEPTH))