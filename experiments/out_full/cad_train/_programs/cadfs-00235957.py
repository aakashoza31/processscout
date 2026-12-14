import sand3d as s3d

OUTER_RADIUS = 304.8
CENTER_HOLE_RADIUS = 6.985
PLATE_THICKNESS = 11.938
UPPER_SLOT_WIDTH = 133.35 - 121.412
UPPER_SLOT_HEIGHT = 228.6 - 211.582
LOWER_UPPER_SLOT_Y = 176.17
LEFT_LOWER_SLOT_Y = 177.8
BOTTOM_SLOT_WIDTH = 179.578 - 154.178
BOTTOM_SLOT_HEIGHT = 125.349 - 113.411

plate = s3d.cylinder("Plate", OUTER_RADIUS * 2, PLATE_THICKNESS)
s3d.hole(plate, CENTER_HOLE_RADIUS * 2)
upper_slot_x = (121.412 + 133.35) / 2
upper_slot_top_y = (211.582 + 228.6) / 2
upper_slot_right_bottom_y = LOWER_UPPER_SLOT_Y + UPPER_SLOT_HEIGHT / 2
upper_slot_left_bottom_y = LEFT_LOWER_SLOT_Y + UPPER_SLOT_HEIGHT / 2
bottom_slot_x = (154.178 + 179.578) / 2
bottom_slot_y = -(113.411 + 125.349) / 2
slots = [
    s3d.at(s3d.extrude("slot", s3d.rect(UPPER_SLOT_WIDTH, UPPER_SLOT_HEIGHT), PLATE_THICKNESS * 2), x=-upper_slot_x, y=upper_slot_top_y, z=-PLATE_THICKNESS / 2),
    s3d.at(s3d.extrude("slot", s3d.rect(UPPER_SLOT_WIDTH, UPPER_SLOT_HEIGHT), PLATE_THICKNESS * 2), x=upper_slot_x, y=upper_slot_top_y, z=-PLATE_THICKNESS / 2),
    s3d.at(s3d.extrude("slot", s3d.rect(UPPER_SLOT_WIDTH, UPPER_SLOT_HEIGHT), PLATE_THICKNESS * 2), x=-upper_slot_x, y=upper_slot_left_bottom_y, z=-PLATE_THICKNESS / 2),
    s3d.at(s3d.extrude("slot", s3d.rect(UPPER_SLOT_WIDTH, UPPER_SLOT_HEIGHT), PLATE_THICKNESS * 2), x=upper_slot_x, y=upper_slot_right_bottom_y, z=-PLATE_THICKNESS / 2),
    s3d.at(s3d.extrude("slot", s3d.rect(BOTTOM_SLOT_WIDTH, BOTTOM_SLOT_HEIGHT), PLATE_THICKNESS * 2), x=-bottom_slot_x, y=bottom_slot_y, z=-PLATE_THICKNESS / 2),
    s3d.at(s3d.extrude("slot", s3d.rect(BOTTOM_SLOT_WIDTH, BOTTOM_SLOT_HEIGHT), PLATE_THICKNESS * 2), x=bottom_slot_x, y=bottom_slot_y, z=-PLATE_THICKNESS / 2),
]
s3d.cut(plate, slots)