import sand3d as s3d

OUTER_DIAMETER = 80.0
HUB_DIAMETER = 30.0
THICKNESS = 12.0
SHELL_THICKNESS = 2.0
BORE_DIAMETER = 10.0
CHAMFER_DIST = 1.0
FIN_COUNT = 8
FIN_WIDTH = 2.0
FIN_DEPTH = 4.0
V_GROOVE_DEPTH = 5.0

pulley = s3d.cylinder("pulley", OUTER_DIAMETER, THICKNESS / 2)
pulley = s3d.at(pulley, z=THICKNESS / 2)
hub = s3d.cylinder("hub", HUB_DIAMETER, THICKNESS / 2)
s3d.join(pulley, hub)
cavity = s3d.cylinder("cavity", OUTER_DIAMETER - 2 * SHELL_THICKNESS, SHELL_THICKNESS)
cavity = s3d.at(cavity, z=THICKNESS - 2 * SHELL_THICKNESS)
s3d.cut(pulley, cavity)
s3d.hole(pulley, BORE_DIAMETER)
s3d.hole(pulley, BORE_DIAMETER, csk=(BORE_DIAMETER + 2 * CHAMFER_DIST, 90), on=s3d.Frame((0, 0, THICKNESS)))
slot = s3d.box("slot", FIN_WIDTH, FIN_DEPTH, THICKNESS + 2 * SHELL_THICKNESS)
slot = s3d.at(slot, x=HUB_DIAMETER / 2 + FIN_WIDTH / 2, y=FIN_DEPTH / 2, z=-SHELL_THICKNESS)
slots = s3d.at(slot, on=s3d.ring(FIN_COUNT, HUB_DIAMETER / 2 + FIN_WIDTH / 2))
s3d.cut(pulley, slots)