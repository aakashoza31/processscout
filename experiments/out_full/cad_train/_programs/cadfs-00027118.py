import sand3d as s3d

OUTER_RADIUS = 500.0
EXTRUSION_DEPTH = 1000.0
TOP_FILLET_RADIUS = 100.0
SLOT_CHAMFER_WIDTH = 25.0
CIRCLE_CENTER_X = 54.81
CIRCLE_CENTER_Y = -7.23
SLOT_LEFT_X = -574.37
SLOT_RIGHT_X = 14.58
SLOT_BOTTOM_Y = -321.37
SLOT_TOP_Y = -99.23

body = s3d.cylinder("ExtrudedProfile", OUTER_RADIUS * 2, EXTRUSION_DEPTH)
body = s3d.at(body, x=CIRCLE_CENTER_X, y=CIRCLE_CENTER_Y)
s3d.fillet(body, TOP_FILLET_RADIUS, edges="top")
slot = s3d.box("slot tool", SLOT_RIGHT_X - SLOT_LEFT_X, SLOT_TOP_Y - SLOT_BOTTOM_Y, EXTRUSION_DEPTH * 2)
slot = s3d.at(slot, x=(SLOT_LEFT_X + SLOT_RIGHT_X) / 2, y=(SLOT_BOTTOM_Y + SLOT_TOP_Y) / 2, z=-EXTRUSION_DEPTH / 2)
s3d.cut(body, slot)
s3d.chamfer(body, SLOT_CHAMFER_WIDTH, edges="cut")