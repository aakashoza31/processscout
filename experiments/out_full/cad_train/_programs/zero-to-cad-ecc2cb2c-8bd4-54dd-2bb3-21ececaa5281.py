import sand3d as s3d

KNOB_LENGTH = 70.0
KNOB_WIDTH = 40.0
KNOB_HEIGHT = 30.0
WALL_THICKNESS = 4.0
SWEEP_RADIUS = 20.0
BOLT_HOLE_DIAMETER = 8.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 1.5

knob = s3d.extrude("knob", s3d.rect(KNOB_LENGTH, KNOB_WIDTH, r=FILLET_RADIUS), KNOB_HEIGHT)
s3d.chamfer(knob, CHAMFER_DISTANCE, angle=45, edges="bottom")
s3d.hole(knob, BOLT_HOLE_DIAMETER, on=s3d.Frame((0, 0, KNOB_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))