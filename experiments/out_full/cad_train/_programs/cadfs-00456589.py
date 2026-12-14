import sand3d as s3d

HALF_WIDTH = 88.9
SHOULDER_X = 47.05
TOP_Y = 25.02
SHELF_Y = -13.08
BOTTOM_Y = -51.18
THICKNESS = 25.4
SLOT_HALF_WIDTH = 12.7
SLOT_BOTTOM_Y = -25.4

profile = s3d.poly([(-HALF_WIDTH, TOP_Y), (-SHOULDER_X, TOP_Y), (-SHOULDER_X, SHELF_Y), (0, SHELF_Y), (SHOULDER_X, SHELF_Y), (SHOULDER_X, TOP_Y), (HALF_WIDTH, TOP_Y), (HALF_WIDTH, BOTTOM_Y), (-HALF_WIDTH, BOTTOM_Y)])
body = s3d.extrude("Stepped bracket", profile, THICKNESS)
slot_profile = s3d.rect(2 * SLOT_HALF_WIDTH, SHELF_Y - SLOT_BOTTOM_Y)
s3d.pocket(body, slot_profile, depth=THICKNESS, on=s3d.Frame((0, (SHELF_Y + SLOT_BOTTOM_Y) / 2, THICKNESS)))