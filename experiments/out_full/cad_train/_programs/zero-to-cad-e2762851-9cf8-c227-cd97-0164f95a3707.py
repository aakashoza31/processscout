import sand3d as s3d

OUTER_DIAMETER = 60
WALL_THICKNESS = 3
KNOB_HEIGHT = 30
RECESS_RADIUS = 20
RECESS_DEPTH = 5
CHAMFER_SIZE = 1.5

INNER_DIAMETER = OUTER_DIAMETER - 2 * WALL_THICKNESS
knob = s3d.extrude("hexagonal_knob", s3d.polygon(6, OUTER_DIAMETER), KNOB_HEIGHT)
bore = s3d.extrude("bore", s3d.polygon(6, INNER_DIAMETER), KNOB_HEIGHT)
s3d.cut(knob, bore)
s3d.chamfer(knob, CHAMFER_SIZE, edges="side")