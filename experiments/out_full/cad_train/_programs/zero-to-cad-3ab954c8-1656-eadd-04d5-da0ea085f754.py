import sand3d as s3d

OUTER_DIAMETER = 80.0
FLANGE_DIAMETER = 100.0
SHELL_THICKNESS = 2.0
SHAFT_LENGTH = 70.0
FLANGE_THICKNESS = 10.0
VENT_PORT_DIAMETER = 8.0
BOLT_HOLE_DIAMETER = 5.0
BOLT_HOLE_SPACING = 30.0
CHAMFER_DISTANCE = 1.0

shaft = s3d.extrude("Accumulator", s3d.circle(OUTER_DIAMETER), SHAFT_LENGTH)
flange = s3d.at(s3d.extrude("Flange", s3d.circle(FLANGE_DIAMETER), FLANGE_THICKNESS), z=SHAFT_LENGTH)
s3d.join(shaft, flange)
shaft_cavity = s3d.at(s3d.extrude("Shaft cavity", s3d.circle(OUTER_DIAMETER - 2 * SHELL_THICKNESS), SHAFT_LENGTH - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
neck = s3d.at(s3d.extrude("Cavity neck", s3d.circle(OUTER_DIAMETER - 2 * SHELL_THICKNESS), 2 * SHELL_THICKNESS), z=SHAFT_LENGTH - 2 * SHELL_THICKNESS)
flange_cavity = s3d.at(s3d.extrude("Flange cavity", s3d.circle(FLANGE_DIAMETER - 2 * SHELL_THICKNESS), FLANGE_THICKNESS - 2 * SHELL_THICKNESS), z=SHAFT_LENGTH + SHELL_THICKNESS)
s3d.cut(shaft, shaft_cavity, neck, flange_cavity)
s3d.hole(shaft, BOLT_HOLE_DIAMETER, on=s3d.grid(2, 2, BOLT_HOLE_SPACING, BOLT_HOLE_SPACING))
vent = s3d.at(s3d.cylinder("Vent cutter", VENT_PORT_DIAMETER, OUTER_DIAMETER), z=SHAFT_LENGTH / 2, ry=90)
s3d.cut(shaft, vent)
s3d.chamfer(shaft, CHAMFER_DISTANCE, edges="top", angle=30)
