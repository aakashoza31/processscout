import sand3d as s3d
import math

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 60.0
THICKNESS = 5.0
TAB_LENGTH = 15.0
TAB_WIDTH = 10.0
OVERLAP = 2.0
OPENING_WIDTH = 30.0
OPENING_HEIGHT = 20.0
HOLE_DIAMETER = 6.0
COUNTERSINK_DIAMETER = 12.0
COUNTERSINK_ANGLE = 82.0
CHAMFER_SIZE = 0.5

plate = s3d.extrude("plate", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT), THICKNESS)
tabs = s3d.at(s3d.extrude("tabs", s3d.rect(TAB_LENGTH, TAB_WIDTH), THICKNESS), on=[s3d.Frame((-OVERALL_WIDTH / 2 - TAB_LENGTH / 2 + OVERLAP, 0, 0)), s3d.Frame((OVERALL_WIDTH / 2 + TAB_LENGTH / 2 - OVERLAP, 0, 0))])
s3d.join(plate, tabs)
s3d.cut(plate, s3d.extrude("opening", s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), THICKNESS + 2 * THICKNESS, both=True))
holes = s3d.ring(3, OPENING_HEIGHT / 2 + 10.0, start=90, angle=180).move(x=-(OPENING_WIDTH / 2 + 10.0))
# Use the six specified rectangular positions as two vertical columns.
frames = [s3d.Frame((-OPENING_WIDTH / 2 - 10.0, -OPENING_HEIGHT / 2 - 10.0, THICKNESS)), s3d.Frame((-OPENING_WIDTH / 2 - 10.0, 0, THICKNESS)), s3d.Frame((-OPENING_WIDTH / 2 - 10.0, OPENING_HEIGHT / 2 + 10.0, THICKNESS)), s3d.Frame((OPENING_WIDTH / 2 + 10.0, -OPENING_HEIGHT / 2 - 10.0, THICKNESS)), s3d.Frame((OPENING_WIDTH / 2 + 10.0, 0, THICKNESS)), s3d.Frame((OPENING_WIDTH / 2 + 10.0, OPENING_HEIGHT / 2 + 10.0, THICKNESS))]
s3d.hole(plate, HOLE_DIAMETER, on=frames, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")