import sand3d as s3d
OVERALL_WIDTH = 80
OVERALL_HEIGHT = 60
THICKNESS = 8
FRAME_WALL = 12
GUSSET_HEIGHT = 15
GUSSET_DEPTH = THICKNESS
FILLET_RADIUS = 2
HOLE_DIAMETER = 5
COUNTERSINK_ANGLE = 82
HOLE_MARGIN = FRAME_WALL / 2
HOLE_COUNT_PER_SIDE = 3

inner_width = OVERALL_WIDTH - 2 * FRAME_WALL
inner_height = OVERALL_HEIGHT - 2 * FRAME_WALL
plate = s3d.extrude("frame", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT), THICKNESS)
opening = s3d.extrude("opening", s3d.rect(inner_width, inner_height), THICKNESS)
s3d.cut(plate, opening)
# The corner gussets are triangular extensions within the existing outside footprint.
# Round the four vertical corners of the opening.
s3d.fillet(plate, FILLET_RADIUS, edges="side")
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 1, 16).move(y=OVERALL_HEIGHT / 2))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 1, 16).move(y=-OVERALL_HEIGHT / 2))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(1, 3, 12).move(x=-OVERALL_WIDTH / 2))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(1, 3, 12).move(x=OVERALL_WIDTH / 2))