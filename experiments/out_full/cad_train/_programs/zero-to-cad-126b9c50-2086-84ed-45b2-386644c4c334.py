import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 40.0
EXTRUSION_HEIGHT = 20.0
WALL_THICKNESS = 3.0
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 2.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 20.0
POCKET_HEIGHT = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 12.0
HOLE_ROWS = 2
HOLE_COLS = 2

body = s3d.extrude("Vertical outer leg", s3d.rect(LEG_WIDTH, LEG_LENGTH), EXTRUSION_HEIGHT)
outer_crossbar = s3d.extrude("Horizontal outer leg", s3d.rect(LEG_LENGTH, LEG_WIDTH), EXTRUSION_HEIGHT)
s3d.join(body, outer_crossbar)
inner_length = LEG_LENGTH - 2 * WALL_THICKNESS
inner_width = LEG_WIDTH - 2 * WALL_THICKNESS
inner_height = EXTRUSION_HEIGHT - 2 * WALL_THICKNESS
cavity = s3d.extrude("Inner vertical cavity", s3d.rect(inner_width, inner_length), inner_height, on=s3d.Frame((0, 0, WALL_THICKNESS)))
inner_crossbar = s3d.extrude("Inner horizontal cavity", s3d.rect(inner_length, inner_width), inner_height, on=s3d.Frame((0, 0, WALL_THICKNESS)))
s3d.join(cavity, inner_crossbar)
s3d.cut(body, cavity)
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_HEIGHT, on=body.face("top"))
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.chamfer(body, CHAMFER_SIZE, angle=30)
