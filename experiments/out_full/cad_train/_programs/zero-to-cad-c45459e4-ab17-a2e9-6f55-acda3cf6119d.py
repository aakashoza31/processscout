import sand3d as s3d
OUTER_DIAMETER = 60.0
WALL_THICKNESS = 5.0
LENGTH = 80.0
RECESS_RADIUS = 20.0
RECESS_DEPTH = 15.0
ENTRY_CHAMFER = 2.0
FLANGE_WIDTH = 10.0
FLANGE_THICKNESS = 5.0
MOUNTING_HOLE_DIA = 8.0
MOUNTING_HOLE_SPACING = 40.0
housing = s3d.tube("Housing", OUTER_DIAMETER, OUTER_DIAMETER - 2 * WALL_THICKNESS, LENGTH)
flange = s3d.at(s3d.cylinder("Flange", OUTER_DIAMETER + 2 * FLANGE_WIDTH, FLANGE_THICKNESS), z=LENGTH)
s3d.join(housing, flange)
recess = s3d.at(s3d.cylinder("Side recess cutter", 2 * RECESS_RADIUS, RECESS_DEPTH), x=OUTER_DIAMETER / 2 - RECESS_DEPTH / 2, z=LENGTH / 2, ry=90)
s3d.cut(housing, recess)
s3d.hole(housing, MOUNTING_HOLE_DIA, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING, on=s3d.Frame((0, 0, LENGTH + FLANGE_THICKNESS))), depth=FLANGE_THICKNESS + WALL_THICKNESS)
s3d.chamfer(housing, ENTRY_CHAMFER, edges="all")