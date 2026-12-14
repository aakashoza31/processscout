import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 20.0
WALL_THICKNESS = 4.0
V_GROOVE_WIDTH = 30.0
V_GROOVE_DEPTH = 8.0
BLIND_HOLE_DIA = 6.0
BLIND_HOLE_DEPTH = 12.0
CHAMFER_SIZE = 1.5
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_SPACING = 12.0
MOUNTING_HOLE_DIA = 5.0
MOUNTING_HOLE_OFFSET = 10.0

part = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(part, CHAMFER_SIZE, edges="side")
groove_profile = s3d.poly([(-V_GROOVE_WIDTH / 2, 0), (0, -V_GROOVE_DEPTH), (V_GROOVE_WIDTH / 2, 0)])
groove = s3d.extrude("V groove cutter", groove_profile, V_GROOVE_DEPTH)
groove = s3d.at(groove, z=BLOCK_HEIGHT - V_GROOVE_DEPTH)
s3d.cut(part, groove)
s3d.hole(part, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=s3d.grid(3, 1, BLOCK_LENGTH / 4))
s3d.hole(part, MOUNTING_HOLE_DIA, on=[s3d.Frame((0, 0, BLOCK_HEIGHT / 2 + MOUNTING_HOLE_OFFSET), normal=(1, 0, 0)), s3d.Frame((0, 0, BLOCK_HEIGHT / 2 - MOUNTING_HOLE_OFFSET), normal=(1, 0, 0))])