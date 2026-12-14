import sand3d as s3d

JAW_LENGTH = 80
JAW_WIDTH = 40
JAW_THICKNESS = 10
SHELL_THICKNESS = 1.0
RIB_WIDTH = 6
RIB_HEIGHT = 4
RIB_THICKNESS = 2.0
HOLE_DIAMETER = 6
HOLE_SPACING = 30
EDGE_CHAMFER = 0.5

body = s3d.extrude("Jaw", s3d.poly([(0, 0), (JAW_LENGTH, 0), (JAW_LENGTH, JAW_WIDTH - 10), s3d.arc(center=(JAW_LENGTH - 5, JAW_WIDTH - 5), r=7.07, start=315, end=405), (0, JAW_WIDTH)]), JAW_THICKNESS)
cavity = s3d.box("Cavity", JAW_LENGTH - 2 * SHELL_THICKNESS, JAW_WIDTH - 2 * SHELL_THICKNESS, JAW_THICKNESS - 2 * SHELL_THICKNESS)
cavity = s3d.at(cavity, x=JAW_LENGTH / 2, y=JAW_WIDTH / 2, z=SHELL_THICKNESS)
s3d.cut(body, cavity)
s3d.chamfer(body, EDGE_CHAMFER, angle=45)
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
rib = s3d.at(rib, y=JAW_WIDTH / 2, z=-RIB_THICKNESS)
s3d.join(body, rib)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(y=JAW_WIDTH / 2))