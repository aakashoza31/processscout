import sand3d as s3d

WIDTH = 70.0
DEPTH = 30.0
THICKNESS = 4.0
FILLET_RADIUS = 2.0
TAB_WIDTH = 12.0
TAB_THICK = 3.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
SLOT_OFFSET = 10.0
HOLE_DIA = 3.0
HOLE_CBORE_DIA = 5.5
HOLE_CBORE_DEPTH = 3.0
HOLE1_X = 20.0
HOLE2_X = 50.0

base = s3d.box("base", WIDTH, DEPTH, THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="top")
tabs = s3d.at(s3d.box("tab", TAB_WIDTH, THICKNESS, TAB_THICK), y=DEPTH / 2 + THICKNESS / 2, z=(THICKNESS - TAB_THICK) / 2)
tab_image = s3d.transform(s3d.copy(tabs), mirror="y")
s3d.join(base, tabs, tab_image)
slot_x = WIDTH / 2 - SLOT_OFFSET - SLOT_WIDTH / 2
slot_tool = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS * 2)
slots = s3d.at(slot_tool, x=slot_x, z=-THICKNESS / 2)
slot_image = s3d.transform(s3d.copy(slots), mirror="x")
s3d.cut(base, slots, slot_image)
s3d.hole(base, HOLE_DIA, on=[(HOLE1_X, 0), (HOLE2_X, 0)], cbore=(HOLE_CBORE_DIA, HOLE_CBORE_DEPTH))