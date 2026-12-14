import sand3d as s3d

PULLEY_DIAMETER = 80.0
PULLEY_WIDTH = 20.0
HUB_DIAMETER = 30.0
HUB_HEIGHT = 10.0
GROOVE_DEPTH = 5.0
SET_SCREW_DIAMETER = 3.0
SET_SCREW_OFFSET = HUB_DIAMETER * 0.35
FILLET_RADIUS = 1.0
NUMBER_OF_TEETH = 3

RIM_RADIUS = PULLEY_DIAMETER / 2
HUB_RADIUS = HUB_DIAMETER / 2
R_START = RIM_RADIUS - GROOVE_DEPTH
EXTRA_DEPTH = FILLET_RADIUS * 2
CUTTER_HEIGHT = PULLEY_WIDTH + EXTRA_DEPTH * 2

pulley = s3d.cylinder("Pulley", PULLEY_DIAMETER, PULLEY_WIDTH)
recess = s3d.at(s3d.cylinder("Underside recess", HUB_DIAMETER, HUB_HEIGHT + EXTRA_DEPTH), z=-EXTRA_DEPTH)
s3d.cut(pulley, recess)
s3d.fillet(pulley, FILLET_RADIUS)
s3d.hole(pulley, SET_SCREW_DIAMETER, on=(SET_SCREW_OFFSET, 0))
lower_groove = s3d.cone("Lower groove cutter", R_START * 2, PULLEY_WIDTH / 2, d2=(R_START + GROOVE_DEPTH) * 2)
upper_groove = s3d.at(s3d.cone("Upper groove cutter", (R_START + GROOVE_DEPTH) * 2, PULLEY_WIDTH / 2, d2=R_START * 2), z=PULLEY_WIDTH / 2)
s3d.cut(pulley, lower_groove, upper_groove)