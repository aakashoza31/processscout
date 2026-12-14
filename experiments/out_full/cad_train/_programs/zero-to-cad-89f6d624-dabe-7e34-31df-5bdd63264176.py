import sand3d as s3d
OUTER_WIDTH = 100
TUBE_LENGTH = 80
WALL_THICKNESS = 5
HOLE_DIAMETER = 10
HOLE_SPACING = 20
HOLE_MARGIN = 15
CHAMFER_SIZE = 2

body = s3d.box("SquareTube", OUTER_WIDTH, OUTER_WIDTH, TUBE_LENGTH)
s3d.chamfer(body, CHAMFER_SIZE, edges="all")
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_length = TUBE_LENGTH - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.box("Cavity", inner_width, inner_width, inner_length), z=WALL_THICKNESS)
s3d.chamfer(cavity, CHAMFER_SIZE, edges="all")
s3d.cut(body, cavity)
frames = s3d.grid(4, 3, HOLE_SPACING, HOLE_SPACING, on=s3d.Frame((0, -5, TUBE_LENGTH / 2 - 5), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(body, HOLE_DIAMETER, on=frames)
