import sand3d as s3d
OUTER_DIAMETER = 60
WALL_THICKNESS = 5
LENGTH = 80
THROUGH_HOLE_DIAMETER = 8
RADIAL_HOLE_DIAMETER = 6
CHAMFER_SIZE = 0.8
SPIRAL_GROOVE_WIDTH = 3
SPIRAL_GROOVE_DEPTH = 2
HELIX_PITCH = 12

part = s3d.tube("parametric_tubular_part", OUTER_DIAMETER, OUTER_DIAMETER - 2 * WALL_THICKNESS, LENGTH)
s3d.chamfer(part, CHAMFER_SIZE, edges="top bottom", angle=20)
s3d.hole(part, RADIAL_HOLE_DIAMETER, depth=WALL_THICKNESS * 3, on=s3d.Frame((0, OUTER_DIAMETER / 2, LENGTH / 2), normal=(0, 1, 0)))
groove_path = s3d.helix(OUTER_DIAMETER - WALL_THICKNESS - SPIRAL_GROOVE_DEPTH / 2, HELIX_PITCH, LENGTH)
groove = s3d.sweep("helical_groove_cutter", s3d.rect(SPIRAL_GROOVE_DEPTH, SPIRAL_GROOVE_WIDTH), groove_path)
s3d.cut(part, groove)