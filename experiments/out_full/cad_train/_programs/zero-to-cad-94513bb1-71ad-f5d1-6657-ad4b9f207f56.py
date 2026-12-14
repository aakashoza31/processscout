import sand3d as s3d

CHUTE_LENGTH = 80.0
CHUTE_WIDTH = 30.0
CHUTE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
V_DEPTH = CHUTE_HEIGHT * 0.6
CHAMFER_SIZE = 0.5
CLEARANCE_HOLE_DIA = 3.0
CLEARANCE_HOLE_SPACING = 20.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = V_DEPTH * 0.4

body = s3d.at(s3d.box("Chute", CHUTE_LENGTH, CHUTE_WIDTH, CHUTE_HEIGHT), z=RIB_HEIGHT)
s3d.chamfer(body, CHAMFER_SIZE)
pocket_profile = s3d.poly([(-CHUTE_WIDTH / 2, 0), (0, -V_DEPTH), (CHUTE_WIDTH / 2, 0)])
pocket_tool = s3d.extrude("Pocket cutter", pocket_profile, V_DEPTH)
pocket_tool = s3d.at(pocket_tool, z=RIB_HEIGHT + CHUTE_HEIGHT - V_DEPTH)
s3d.cut(body, pocket_tool)
rib = s3d.box("Rib", RIB_THICKNESS, CHUTE_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, z=0)
s3d.join(body, rib)
hole_frames = s3d.grid(2, 2, CHUTE_HEIGHT / 2, CLEARANCE_HOLE_SPACING).turn(ry=90).move(z=RIB_HEIGHT + CHUTE_HEIGHT / 2)
s3d.hole(body, CLEARANCE_HOLE_DIA, on=hole_frames, depth=CHUTE_LENGTH)
