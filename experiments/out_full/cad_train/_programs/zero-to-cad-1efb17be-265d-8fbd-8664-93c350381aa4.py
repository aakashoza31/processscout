import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 6.0
INNER_MARGIN = 10.0
FILLET_RADIUS = 2.0
EDGE_CHAMFER = 0.5
HOLE_DIAMETER = 7.0
HOLE_PITCH_X = 30.0
HOLE_PITCH_Y = 30.0

INNER_WIDTH = PLATE_WIDTH - 2 * INNER_MARGIN
INNER_DEPTH = PLATE_DEPTH - 2 * INNER_MARGIN

outer = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=FILLET_RADIUS), PLATE_THICKNESS)
opening = s3d.extrude("Opening tool", s3d.rect(INNER_WIDTH, INNER_DEPTH, r=FILLET_RADIUS), PLATE_THICKNESS + 2 * EDGE_CHAMFER)
opening = s3d.at(opening, z=-EDGE_CHAMFER)
s3d.cut(outer, opening)
notches = s3d.ring(3, HOLE_PITCH_X, start=180, angle=180).move(y=-HOLE_PITCH_Y)
# Explicit frame sets reflect the two outer rows and the two middle notches.
frames = [(-HOLE_PITCH_X, -HOLE_PITCH_Y), (0, -HOLE_PITCH_Y), (HOLE_PITCH_X, -HOLE_PITCH_Y), (-HOLE_PITCH_X / 2, 0), (HOLE_PITCH_X / 2, 0), (-HOLE_PITCH_X, HOLE_PITCH_Y), (0, HOLE_PITCH_Y), (HOLE_PITCH_X, HOLE_PITCH_Y)]
s3d.hole(outer, HOLE_DIAMETER, on=frames)
s3d.chamfer(outer, EDGE_CHAMFER, edges="top")