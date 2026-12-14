import sand3d as s3d

OUTER_RADIUS = 4.25
OUTER_END_CENTER = 35.0
SLOT_HALF_WIDTH = 1.75
SLOT_TOP = 33.26
SLOT_BOTTOM = -34.74
THICKNESS = 3.24

profile = s3d.poly([
    (-OUTER_RADIUS, -OUTER_END_CENTER),
    (OUTER_RADIUS, -OUTER_END_CENTER),
    (OUTER_RADIUS, OUTER_END_CENTER),
    s3d.arc(center=(0, OUTER_END_CENTER), r=OUTER_RADIUS, start=0, end=180),
    (-OUTER_RADIUS, -OUTER_END_CENTER),
    s3d.arc(center=(0, -OUTER_END_CENTER), r=OUTER_RADIUS, start=180, end=360),
])
plate = s3d.extrude("StadiumPlate", profile, THICKNESS)
slot_length = SLOT_TOP - SLOT_BOTTOM
slot_center_y = (SLOT_TOP + SLOT_BOTTOM) / 2
cutter = s3d.at(s3d.extrude("SlotCutter", s3d.rect(2 * SLOT_HALF_WIDTH, slot_length), THICKNESS + 2), z=-1)
s3d.cut(plate, cutter)