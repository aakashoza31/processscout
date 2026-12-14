import sand3d as s3d

OUTER_WIDTH = 30.0
OUTER_HEIGHT = 60.0
DUCT_LENGTH = 80.0
WALL_THICKNESS = 1.0
FILLET_RADIUS = 0.5
HOLE_DIAMETER = 5.6
INNER_MARGIN = 5.0
NUM_HOLES = 6
CAVITY_WIDTH = OUTER_WIDTH - WALL_THICKNESS
CAVITY_HEIGHT = OUTER_HEIGHT - 2 * WALL_THICKNESS
HOLE_SPACING = (DUCT_LENGTH - 2 * INNER_MARGIN) / (NUM_HOLES - 1)

body = s3d.box("Duct", OUTER_WIDTH, OUTER_HEIGHT, DUCT_LENGTH)
s3d.chamfer(body, FILLET_RADIUS, edges="side", angle=1)
cavity = s3d.box("Cavity", CAVITY_WIDTH, CAVITY_HEIGHT, DUCT_LENGTH + 2 * WALL_THICKNESS)
s3d.at(cavity, x=WALL_THICKNESS / 2, z=-WALL_THICKNESS)
s3d.cut(body, cavity)
end_a = s3d.Frame((0, -OUTER_HEIGHT / 2 + WALL_THICKNESS / 2, DUCT_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1))
end_b = s3d.Frame((0, OUTER_HEIGHT / 2 - WALL_THICKNESS / 2, DUCT_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1))
hole_frames = s3d.grid(1, NUM_HOLES, 0, HOLE_SPACING, on=end_a) + s3d.grid(1, NUM_HOLES, 0, HOLE_SPACING, on=end_b)
s3d.hole(body, HOLE_DIAMETER, on=hole_frames)
