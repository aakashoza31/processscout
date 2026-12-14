import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 8.0
SHELL_THICKNESS = 1.5
CENTRAL_HOLE_DIAMETER = 12.0
TAP_DIAMETER = 10.5
TAP_DEPTH = 6.0
VENT_SLOT_LENGTH = 20.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_COUNT = 12
EDGE_CHAMFER = 0.8

plate = s3d.extrude("Plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
cavity_depth = PLATE_THICKNESS - 2 * SHELL_THICKNESS
cavity_outer = s3d.cylinder("Cavity outer", OUTER_DIAMETER - 2 * SHELL_THICKNESS, cavity_depth)
cavity_inner = s3d.cylinder("Cavity inner", CENTRAL_HOLE_DIAMETER + 2 * SHELL_THICKNESS, cavity_depth + 2 * SHELL_THICKNESS)
s3d.cut(cavity_outer, cavity_inner)
s3d.cut(plate, s3d.at(cavity_outer, z=SHELL_THICKNESS))
s3d.chamfer(plate, EDGE_CHAMFER)
slot_radius = OUTER_DIAMETER / 2 - SHELL_THICKNESS - VENT_SLOT_WIDTH / 2
slot_tool = s3d.extrude("Vent cutter", s3d.rect(VENT_SLOT_LENGTH, VENT_SLOT_WIDTH), PLATE_THICKNESS)
s3d.cut(plate, s3d.at(slot_tool, on=s3d.ring(VENT_SLOT_COUNT, slot_radius)) )