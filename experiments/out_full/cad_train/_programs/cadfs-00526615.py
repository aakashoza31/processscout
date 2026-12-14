import sand3d as s3d
import math

RADIUS = 5.0
BODY_DEPTH = 15.0
SLOT_X_OUTER = 5.93
SLOT_X_INNER = 2.94
SLOT_Y_BOTTOM = -0.41
SLOT_Y_TOP = 0.352
SLOT_DEPTH = 1.5875
CHAMFER_WIDTH = 1.59

body = s3d.cylinder("Body", RADIUS * 2, BODY_DEPTH)
slot_width = SLOT_Y_TOP - SLOT_Y_BOTTOM
slot_half_width = slot_width / 2
slot_y_center = (SLOT_Y_TOP + SLOT_Y_BOTTOM) / 2
slot_inner_tip = SLOT_X_INNER + min(CHAMFER_WIDTH, slot_half_width)
slot_profile = s3d.poly([
    (SLOT_X_INNER, SLOT_Y_BOTTOM),
    (SLOT_X_OUTER + RADIUS, SLOT_Y_BOTTOM),
    (SLOT_X_OUTER + RADIUS, SLOT_Y_TOP),
    (SLOT_X_INNER, SLOT_Y_TOP),
    (slot_inner_tip, slot_y_center),
])
slot_tool = s3d.extrude("Slot cutter", slot_profile, SLOT_DEPTH)
slot_tool = s3d.at(slot_tool, z=BODY_DEPTH - SLOT_DEPTH)
s3d.cut(body, slot_tool)