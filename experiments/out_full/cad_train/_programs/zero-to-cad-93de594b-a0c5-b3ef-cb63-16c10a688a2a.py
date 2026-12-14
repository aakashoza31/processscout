import sand3d as s3d

OUTER_SIZE = 80.0
WALL_THICKNESS = 1.5
DUCT_LENGTH = 100.0
CENTRAL_RIB_WIDTH = 5.0
SCREW_HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 30.0
ROW_SPACING = 30.0
CHAMFER_SIZE = 0.5

inner_height = OUTER_SIZE - 2 * WALL_THICKNESS

outer = s3d.box("duct", OUTER_SIZE, OUTER_SIZE, DUCT_LENGTH)
cavity = s3d.at(s3d.box("cavity", inner_height, inner_height, DUCT_LENGTH), z=-WALL_THICKNESS)
s3d.cut(outer, cavity)
rib = s3d.box("central_rib", CENTRAL_RIB_WIDTH, inner_height, DUCT_LENGTH)
s3d.join(outer, rib)
hole_frames = s3d.grid(2, 3, HOLE_SPACING_X, ROW_SPACING, on=s3d.Frame((0, OUTER_SIZE / 2, DUCT_LENGTH / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(outer, SCREW_HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(outer, CHAMFER_SIZE, angle=20.0)
