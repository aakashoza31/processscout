import sand3d as s3d

TOTAL_WIDTH = 60.0
TOTAL_DEPTH = 40.0
TOTAL_HEIGHT = 30.0
WALL_THICKNESS = 4.0
LIP_HEIGHT = 3.0
LIP_CHAMFER = 0.5
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 2.0
GROOVE_OFFSET_FROM_FRONT = 15.0

outer = s3d.extrude("Socket", s3d.poly([(-TOTAL_WIDTH / 2, -TOTAL_DEPTH / 2), (TOTAL_WIDTH / 2, -TOTAL_DEPTH / 2), (TOTAL_WIDTH / 2 - LIP_CHAMFER, TOTAL_DEPTH / 2), (-TOTAL_WIDTH / 2 + LIP_CHAMFER, TOTAL_DEPTH / 2)]), TOTAL_HEIGHT)
inner_width = TOTAL_WIDTH - 2 * WALL_THICKNESS
inner_depth = TOTAL_DEPTH - WALL_THICKNESS
cavity_front_y = TOTAL_DEPTH / 2 - WALL_THICKNESS
inner_center_y = cavity_front_y - inner_depth / 2
inner_height = TOTAL_HEIGHT - LIP_HEIGHT
cavity_clearance = WALL_THICKNESS
cavity_cut_height = inner_height + cavity_clearance
cavity = s3d.at(s3d.box("InnerCavity", inner_width, inner_depth, cavity_cut_height), y=inner_center_y, z=LIP_HEIGHT)
s3d.cut(outer, cavity)