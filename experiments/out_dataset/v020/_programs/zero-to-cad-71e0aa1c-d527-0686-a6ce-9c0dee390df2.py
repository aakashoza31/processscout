import sand3d as s3d

TOTAL_HEIGHT = 80.0
BOTTOM_RADIUS = 20.0
TOP_RADIUS = 10.0
WALL_THICKNESS = 4.0
THREAD_HOLE_DIA = 8.0
KEYWAY_WIDTH = 5.0
KEYWAY_LENGTH = 30.0
KEYWAY_DEPTH = 2.5
CHAMFER = 0.5

mid_height = 0.5 * TOTAL_HEIGHT
inner_bottom_radius = BOTTOM_RADIUS - WALL_THICKNESS
inner_top_radius = TOP_RADIUS - WALL_THICKNESS
cutter_clearance = CHAMFER
inner_radius_slope = (inner_bottom_radius - inner_top_radius) / TOTAL_HEIGHT
inner_cutter_height = TOTAL_HEIGHT + 2.0 * cutter_clearance
inner_cutter_bottom_radius = inner_bottom_radius + inner_radius_slope * cutter_clearance
inner_cutter_top_radius = inner_top_radius - inner_radius_slope * cutter_clearance

part = s3d.cone("ZSpacer", 2 * BOTTOM_RADIUS, TOTAL_HEIGHT, d2=2 * TOP_RADIUS)
inner = s3d.cone("inner cutter", 2 * inner_cutter_bottom_radius, inner_cutter_height, d2=2 * inner_cutter_top_radius)
inner = s3d.at(inner, z=-cutter_clearance)
s3d.cut(part, inner)
keyway_center_radius = (BOTTOM_RADIUS - (BOTTOM_RADIUS - TOP_RADIUS) * 0.5) - KEYWAY_DEPTH / 2
keyway = s3d.box("keyway", KEYWAY_DEPTH, KEYWAY_WIDTH, KEYWAY_LENGTH)
keyway = s3d.at(keyway, x=keyway_center_radius, z=mid_height)
s3d.cut(part, keyway)
s3d.chamfer(part, CHAMFER, angle=10.0)
