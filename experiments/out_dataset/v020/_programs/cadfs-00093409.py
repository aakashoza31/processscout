import sand3d as s3d

OUTER_RADIUS = 18.75
INNER_RADIUS = 12.5
WALL_HEIGHT = 99.9998
EXTRUSION_OFFSET = 25.4
SLOT_HALF_WIDTH = 4.0005
SLOT_BOTTOM_Y = 8.5
SLOT_TOP_Y = 16.5
SLOT_DEPTH = 25.4

body = s3d.cylinder("Tubular body", 2 * OUTER_RADIUS, WALL_HEIGHT)
s3d.at(body, z=EXTRUSION_OFFSET)
s3d.hole(body, 2 * INNER_RADIUS, depth=WALL_HEIGHT)
slot_height = SLOT_TOP_Y - SLOT_BOTTOM_Y
slot_center_y = (SLOT_BOTTOM_Y + SLOT_TOP_Y) / 2
slot_tool = s3d.box("Top slot cutter", 2 * SLOT_HALF_WIDTH, slot_height, SLOT_DEPTH + EXTRUSION_OFFSET)
s3d.at(slot_tool, y=slot_center_y, z=EXTRUSION_OFFSET + WALL_HEIGHT - SLOT_DEPTH / 2 - (SLOT_DEPTH + EXTRUSION_OFFSET) / 2)
s3d.cut(body, slot_tool)
s3d.at(body, z=0, anchor="-Z")