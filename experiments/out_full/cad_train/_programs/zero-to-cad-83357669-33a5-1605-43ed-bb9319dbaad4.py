import sand3d as s3d

KNOB_DIAMETER = 70.0
KNOB_HEIGHT = 25.0
WALL_THICKNESS = 3.0
FILLET_RADIUS = 5.0
GROOVE_WIDTH = 35.0
GROOVE_LENGTH = KNOB_HEIGHT * 0.5
GROOVE_DEPTH = WALL_THICKNESS + 0.5
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0

body = s3d.extrude("Knob", s3d.circle(KNOB_DIAMETER), KNOB_HEIGHT)
s3d.fillet(body, FILLET_RADIUS)
cavity = s3d.extrude("Interior cavity", s3d.circle(KNOB_DIAMETER - 2 * WALL_THICKNESS), KNOB_HEIGHT - 2 * WALL_THICKNESS)
s3d.fillet(cavity, FILLET_RADIUS - WALL_THICKNESS)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
groove = s3d.box("Groove cutter", GROOVE_WIDTH, GROOVE_DEPTH + WALL_THICKNESS + 1.0, GROOVE_LENGTH)
s3d.at(groove, y=-KNOB_DIAMETER / 2, z=(KNOB_HEIGHT - GROOVE_LENGTH) / 2 - GROOVE_LENGTH / 2)
s3d.cut(body, groove)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))