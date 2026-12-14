import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
HOUSING_LENGTH = 50.0
FLANGE_THICKNESS = 10.0
FLANGE_OUTER_RADIUS = 45.0
SHELL_THICKNESS = 5.0
VENT_HOLE_DIAMETER = 8.0
VENT_HOLE_CENTER_Z = HOUSING_LENGTH / 2.0
WAVE_GROOVE_DEPTH = 2.0
WAVE_GROOVE_WIDTH = 5.0
WAVE_GROOVE_COUNT = 4
WAVE_GROOVE_SPACING = 2.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5

body = s3d.cylinder("housing", 2 * OUTER_RADIUS, HOUSING_LENGTH)
flange = s3d.at(s3d.cylinder("flange", 2 * FLANGE_OUTER_RADIUS, FLANGE_THICKNESS), z=HOUSING_LENGTH)
s3d.join(body, flange)
s3d.fillet(body, FILLET_RADIUS, edges="all")
cavity_bottom = SHELL_THICKNESS
cavity_top = HOUSING_LENGTH + FLANGE_THICKNESS - SHELL_THICKNESS
cavity = s3d.at(s3d.cylinder("shell cavity", 2 * (OUTER_RADIUS - SHELL_THICKNESS), cavity_top - cavity_bottom), z=cavity_bottom)
s3d.cut(body, cavity)
bore = s3d.at(s3d.cylinder("central bore", 2 * INNER_RADIUS, HOUSING_LENGTH + 2 * SHELL_THICKNESS), z=-SHELL_THICKNESS)
s3d.cut(body, bore)
vent = s3d.at(s3d.cylinder("vent", VENT_HOLE_DIAMETER, 2 * FLANGE_OUTER_RADIUS), x=INNER_RADIUS + SHELL_THICKNESS / 2, z=VENT_HOLE_CENTER_Z, rx=90)
s3d.cut(body, vent)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="all")