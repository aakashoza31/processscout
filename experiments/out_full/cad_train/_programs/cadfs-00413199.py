import sand3d as s3d

END_CENTER_OFFSET = 50.0
OUTER_RADIUS = 5.5
EXTRUSION_DEPTH = 10.0
SHELL_THICKNESS = 3.0
HOLE_RADIUS = 2.5

part = s3d.extrude("channel", s3d.slot(2 * END_CENTER_OFFSET + 2 * OUTER_RADIUS, 2 * OUTER_RADIUS), EXTRUSION_DEPTH)
cavity_length = 2 * END_CENTER_OFFSET - 2 * SHELL_THICKNESS
cavity_width = 2 * (OUTER_RADIUS - SHELL_THICKNESS)
cavity_depth = EXTRUSION_DEPTH - SHELL_THICKNESS + SHELL_THICKNESS
cavity = s3d.at(s3d.box("cavity", cavity_length, cavity_width, cavity_depth), z=SHELL_THICKNESS)
s3d.cut(part, cavity)
s3d.hole(part, 2 * HOLE_RADIUS, on=[(-END_CENTER_OFFSET, 0), (END_CENTER_OFFSET, 0)])