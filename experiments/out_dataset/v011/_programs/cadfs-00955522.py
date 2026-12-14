import sand3d as s3d

OUTER_RADIUS = 18.6
INNER_RADIUS = 17.1
EXTRUSION_DEPTH = 80.0
EXTRUSION_OFFSET = 25.0
EDGE_FILLET_RADIUS = 0.5
SLOT_X_MIN = -22.06
SLOT_X_MAX = -1.54
SLOT_Y_MIN = -21.54
SLOT_Y_MAX = -1.55

sleeve = s3d.tube("Sleeve", OUTER_RADIUS * 2, INNER_RADIUS * 2, EXTRUSION_DEPTH)
sleeve = s3d.at(sleeve, x=-0.0248)
slot = s3d.box("Slot cutter", SLOT_X_MAX - SLOT_X_MIN, SLOT_Y_MAX - SLOT_Y_MIN, EXTRUSION_DEPTH + 2 * 2.0)
slot = s3d.at(slot, x=(SLOT_X_MIN + SLOT_X_MAX) / 2 - 0.0248, y=(SLOT_Y_MIN + SLOT_Y_MAX) / 2, z=EXTRUSION_DEPTH / 2)
sleeve = s3d.cut(sleeve, slot)
s3d.chamfer(sleeve, EDGE_FILLET_RADIUS, angle=30)