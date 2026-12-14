import sand3d as s3d
KNOB_OUTER_RADIUS = 30.0
KNOB_HEIGHT = 45.0
SHELL_THICKNESS = 4.0
CENTRAL_HOLE_DIAMETER = 12.0
FLANGE_RADIUS = 45.0
FLANGE_HEIGHT = 8.0
FLANGE_BEVEL = 1.0
RIB_COUNT = 6
RIB_THICKNESS = 2.0
RIB_HEIGHT = 20.0
RIB_WIDTH = 12.0
INNER_RADIUS = KNOB_OUTER_RADIUS - SHELL_THICKNESS
body = s3d.cylinder("Body", 2 * KNOB_OUTER_RADIUS, KNOB_HEIGHT)
flange = s3d.cylinder("Flange", 2 * FLANGE_RADIUS, FLANGE_HEIGHT)
s3d.chamfer(flange, FLANGE_BEVEL, edges="top", angle=45)
s3d.join(body, flange)
cavity_depth = KNOB_HEIGHT - 2 * SHELL_THICKNESS
cavity = s3d.at(s3d.cylinder("Cavity", 2 * INNER_RADIUS, cavity_depth), z=SHELL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, CENTRAL_HOLE_DIAMETER)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), y=-RIB_WIDTH / 2, z=(KNOB_HEIGHT - RIB_HEIGHT) / 2)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, INNER_RADIUS + RIB_THICKNESS / 2))
s3d.join(body, ribs)