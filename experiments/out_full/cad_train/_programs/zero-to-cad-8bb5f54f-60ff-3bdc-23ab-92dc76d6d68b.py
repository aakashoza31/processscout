import sand3d as s3d
OUTER_DIAMETER = 80
DISK_THICKNESS = 12
SHELL_THICKNESS = 2
CENTRAL_HOLE_DIAMETER = 30
PERIMETER_CHAMFER = 0.8
OUTER_APOTHEM = OUTER_DIAMETER / 2 * 0.866
INNER_DIAMETER = 2 * (OUTER_APOTHEM - SHELL_THICKNESS) / 0.866
body = s3d.extrude("Shell", s3d.polygon(6, OUTER_DIAMETER), DISK_THICKNESS)
s3d.chamfer(body, PERIMETER_CHAMFER, edges="side")
cavity = s3d.extrude("Cavity", s3d.polygon(6, INNER_DIAMETER), DISK_THICKNESS - 2 * SHELL_THICKNESS)
s3d.chamfer(cavity, PERIMETER_CHAMFER, edges="side")
s3d.at(cavity, z=SHELL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, CENTRAL_HOLE_DIAMETER)