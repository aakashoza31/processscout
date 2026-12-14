import sand3d as s3d
OUTER_RADIUS = 40
HEIGHT = 30
SHELL_THICKNESS = 3
RIB_WIDTH = 20
RIB_HEIGHT = 10
RIB_DEPTH = 5
HINGE_GAP = 8
BOLT_HOLE_DIAMETER = 5
CHAMFER_DISTANCE = 0.5
shell = s3d.cylinder("ShellClamp", OUTER_RADIUS * 2, HEIGHT)
cavity = s3d.cylinder("Inner cavity", (OUTER_RADIUS - SHELL_THICKNESS) * 2, HEIGHT - 2 * SHELL_THICKNESS)
cavity = s3d.at(cavity, z=SHELL_THICKNESS)
s3d.cut(shell, cavity)
rib_center_radius = OUTER_RADIUS - SHELL_THICKNESS - RIB_DEPTH / 2
rib = s3d.box("Rib cutter", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH)
rib = s3d.at(rib, x=rib_center_radius, z=HEIGHT / 2 - RIB_DEPTH / 2)
s3d.cut(shell, rib)
slot = s3d.box("Hinge slot cutter", HINGE_GAP, HEIGHT - 2 * SHELL_THICKNESS, HEIGHT)
slot = s3d.at(slot, x=OUTER_RADIUS - SHELL_THICKNESS / 2, z=HEIGHT / 2)
s3d.cut(shell, slot)
hole = s3d.cylinder("Bolt hole cutter", BOLT_HOLE_DIAMETER, HEIGHT)
hole = s3d.at(hole, x=OUTER_RADIUS - HINGE_GAP / 2)
s3d.cut(shell, hole)
s3d.chamfer(shell, CHAMFER_DISTANCE, edges="top")