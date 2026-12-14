import sand3d as s3d
OUTER_HALF_WIDTH = 39.75
OUTER_FRONT_Y = -2.5
OUTER_BACK_Y = -26.5
WALL_THICKNESS = 3.0
EXTRUSION_FRONT = 45.0
EXTRUSION_BACK = 25.0
FEATURE_HALF_SPACING = 17.5
FEATURE_WIDTH = 4.0
FEATURE_HEIGHT = 4.0
FEATURE_PROJECTION = 4.0
CENTER_SLOT_HALF_WIDTH = 2.0
CENTER_SLOT_HEIGHT = 4.0
outer_width = 2 * OUTER_HALF_WIDTH
outer_height = OUTER_FRONT_Y - OUTER_BACK_Y
solid_depth = EXTRUSION_FRONT + EXTRUSION_BACK
solid_center_z = (EXTRUSION_FRONT - EXTRUSION_BACK) / 2
outer_y = (OUTER_FRONT_Y + OUTER_BACK_Y) / 2 + 12.5
outer = s3d.at(s3d.box("outer frame", outer_width, outer_height, solid_depth), y=outer_y)
opening = s3d.at(s3d.box("opening tool", outer_width - 2 * WALL_THICKNESS, outer_height - 2 * WALL_THICKNESS, solid_depth + 2 * WALL_THICKNESS), y=outer_y, z=-WALL_THICKNESS)
s3d.cut(outer, opening)
front_y_center = OUTER_FRONT_Y + FEATURE_PROJECTION / 2 + 12.5
tabs = s3d.at(s3d.box("front tab", FEATURE_WIDTH, FEATURE_PROJECTION, FEATURE_HEIGHT), on=s3d.grid(2, 1, 2 * FEATURE_HALF_SPACING), y=front_y_center, z=solid_center_z - FEATURE_HEIGHT / 2)
s3d.join(outer, tabs)
center = s3d.at(s3d.box("center tab", 2 * CENTER_SLOT_HALF_WIDTH, FEATURE_PROJECTION, CENTER_SLOT_HEIGHT), y=front_y_center, z=solid_center_z - CENTER_SLOT_HEIGHT / 2)
s3d.join(outer, center)
ribs = s3d.at(s3d.box("front rib", 2, FEATURE_PROJECTION, 12), on=s3d.grid(2, 1, 2 * FEATURE_HALF_SPACING), y=front_y_center, z=solid_center_z - 6)
s3d.join(outer, ribs)