import sand3d as s3d
HEX_RADIUS = 30.0
HEIGHT = 20.0
GROOVE_WIDTH = 12.0
GROOVE_DEPTH = 4.0
GROOVE_HEIGHT_RATIO = 0.6
WALL_THICKNESS = 2.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.8
HOLE_DIAMETER = 3.0
HOLE_DEPTH = 5.0
HOLE_PATTERN_DISTANCE = 10.0

outer_circumradius = HEX_RADIUS / 2
inner_circumradius = outer_circumradius - WALL_THICKNESS
groove_height = HEIGHT * GROOVE_HEIGHT_RATIO
solid = s3d.extrude("HexSpacer", s3d.polygon(6, HEX_RADIUS), HEIGHT)
s3d.chamfer(solid, CHAMFER_DISTANCE, angle=30)
groove = s3d.at(s3d.box("Groove cutter", GROOVE_DEPTH + WALL_THICKNESS, GROOVE_WIDTH + 2 * WALL_THICKNESS, groove_height + 2 * WALL_THICKNESS), x=-outer_circumradius + (GROOVE_DEPTH + WALL_THICKNESS) / 2, z=(HEIGHT - groove_height - 2 * WALL_THICKNESS) / 2)
s3d.cut(solid, groove)
cavity = s3d.at(s3d.extrude("Cavity cutter", s3d.polygon(6, 2 * inner_circumradius), HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(solid, cavity)
s3d.hole(solid, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(0, 0, HEIGHT), (HOLE_PATTERN_DISTANCE, 0, HEIGHT), (-HOLE_PATTERN_DISTANCE, 0, HEIGHT), (0, HOLE_PATTERN_DISTANCE, HEIGHT), (0, -HOLE_PATTERN_DISTANCE, HEIGHT)])