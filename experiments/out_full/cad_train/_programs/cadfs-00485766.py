import sand3d as s3d

OUTER_WIDTH = 156
OUTER_DEPTH = OUTER_WIDTH
HEIGHT = 15
RIM_THICKNESS = 2.5
FLOOR_THICKNESS = 5
SLOT_LENGTH = 70
SLOT_WIDTH = 5
BOTTOM_EDGE_RADIUS = 5
BEVEL_SEGMENTS = 8

INNER_WIDTH = OUTER_WIDTH - 2 * RIM_THICKNESS

tray = s3d.box("Tray", OUTER_WIDTH, OUTER_DEPTH, HEIGHT)
tray = s3d.fillet(tray, BOTTOM_EDGE_RADIUS, edges="bottom")
recess = s3d.box("Interior recess", INNER_WIDTH, INNER_WIDTH, HEIGHT - FLOOR_THICKNESS)
recess = s3d.at(recess, z=FLOOR_THICKNESS)
s3d.cut(tray, recess)
slot = s3d.box("Floor slot", SLOT_LENGTH, SLOT_WIDTH, FLOOR_THICKNESS + 2)
slot = s3d.at(slot, z=-1)
s3d.cut(tray, slot)