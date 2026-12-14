import sand3d as s3d

DUCT_WIDTH = 80.0
DUCT_HEIGHT = 80.0
DUCT_LENGTH = 100.0
WALL_THICKNESS = 2.0
WEB_THICKNESS = 2.0
CHAMFER_SIZE = 0.5
M4_DIAMETER = 4.0
HOLE_SPACING = DUCT_LENGTH * 0.4

outer = s3d.extrude("duct", s3d.rect(DUCT_WIDTH, DUCT_HEIGHT, chamfer=CHAMFER_SIZE), DUCT_LENGTH)
cavity = s3d.at(s3d.box("cavity", DUCT_WIDTH - 2 * WALL_THICKNESS, DUCT_HEIGHT - 2 * WALL_THICKNESS, DUCT_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
web = s3d.at(s3d.box("internal_web", WEB_THICKNESS, DUCT_HEIGHT - 2 * WALL_THICKNESS, DUCT_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.join(outer, web)
hole_depth = WALL_THICKNESS + M4_DIAMETER / 2
side_holes = s3d.ring(4, DUCT_WIDTH / 2 - hole_depth / 2, start=0, angle=360, on=s3d.Frame((0, 0, 0), normal=(0, 0, 1)).move(z=DUCT_LENGTH / 2).turn(ry=90))
s3d.hole(outer, M4_DIAMETER, depth=hole_depth, on=side_holes)