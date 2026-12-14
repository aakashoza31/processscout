import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
LEG_THICKNESS = 5.0
EXTRUDE_LENGTH = 30.0
SHELL_THICKNESS = 1.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 15.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 10.0

body = s3d.extrude("L_shell", s3d.poly([(-40, -11.5), (40, -11.5), (40, -6.5), (-20, -6.5), (-20, 3.5), (-40, 3.5)]), EXTRUDE_LENGTH)
cavity = s3d.extrude("Shell_cavity", s3d.poly([(-39, -10.5), (39, -10.5), (39, -7.5), (-20, -7.5), (-21, -7.5), (-21, 7.5), (-39, 7.5)]), EXTRUDE_LENGTH - 2 * SHELL_THICKNESS)
cavity = s3d.at(cavity, z=SHELL_THICKNESS)
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_SIZE)
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((0, -11.5, EXTRUDE_LENGTH / 2 + (-LEG_WIDTH / 2 + HOLE_OFFSET)), normal=(0, 1, 0), up=(0, 0, 1)))
rib = s3d.box("Stiffening_rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, x=-30, y=9.25, z=EXTRUDE_LENGTH / 2 - RIB_HEIGHT / 2)
s3d.join(body, rib)