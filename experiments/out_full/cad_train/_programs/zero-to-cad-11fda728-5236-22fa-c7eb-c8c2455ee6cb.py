import sand3d as s3d
OUTER_WIDTH = 80.0
OUTER_HEIGHT = 70.0
OUTER_DEPTH = 30.0
WALL_THICKNESS = 8.0
GROOVE_WIDTH = 40.0
GROOVE_HEIGHT = 20.0
GROOVE_DEPTH = 4.0
FILLET_RADIUS = 3.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 15.0
RIB_DEPTH = 4.0

side_wall = s3d.box("Side wall", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
inner_cavity = s3d.box("Inner cavity cutter", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - WALL_THICKNESS)
inner_cavity = s3d.at(inner_cavity, z=WALL_THICKNESS)
s3d.cut(side_wall, inner_cavity)
groove_cutter = s3d.box("Groove cutter", GROOVE_WIDTH, GROOVE_DEPTH + WALL_THICKNESS, GROOVE_HEIGHT)
groove_cutter = s3d.at(groove_cutter, y=OUTER_DEPTH / 2 - WALL_THICKNESS / 2 + (GROOVE_DEPTH + WALL_THICKNESS) / 2, z=OUTER_HEIGHT / 2 - GROOVE_HEIGHT / 2)
s3d.cut(side_wall, groove_cutter)