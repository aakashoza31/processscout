import sand3d as s3d

CIRCLE_RADIUS = 20
EXTRUSION_HEIGHT = 10
SHELL_THICKNESS = 1
HOLE_DIAMETER = 4

part = s3d.cylinder("ParametricCup", CIRCLE_RADIUS * 2, EXTRUSION_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", (CIRCLE_RADIUS - SHELL_THICKNESS) * 2, EXTRUSION_HEIGHT - SHELL_THICKNESS), z=SHELL_THICKNESS)
bore = s3d.cylinder("bore", HOLE_DIAMETER, SHELL_THICKNESS)
s3d.cut(part, cavity, bore)