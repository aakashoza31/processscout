import sand3d as s3d

CLAMP_LENGTH = 80.0
CLAMP_WIDTH = 30.0
CLAMP_THICKNESS = 8.0
BOSS_LENGTH = 20.0
BOSS_WIDTH = 25.0
BOSS_HEIGHT = CLAMP_THICKNESS
HOLE_DIAMETER = 6.0
MOUNT_HOLE_DIAMETER = 4.0
RIB_WIDTH = 3.0
RIB_THICKNESS = 2.0
RIB_SPACING = 10.0
CHAMFER_DISTANCE = 1.0
MARGIN = 5.0
NUM_RIBS = 4
BOSS_OFFSET_X = -CLAMP_LENGTH / 2 + MARGIN + BOSS_LENGTH / 2
RIB_PITCH = RIB_WIDTH + RIB_SPACING
RIB_START_X = -CLAMP_LENGTH / 2 + MARGIN + RIB_WIDTH / 2

base = s3d.box("clamp", CLAMP_LENGTH, CLAMP_WIDTH, CLAMP_THICKNESS)
boss = s3d.at(s3d.box("boss", BOSS_LENGTH, BOSS_WIDTH, BOSS_HEIGHT), x=BOSS_OFFSET_X, z=CLAMP_THICKNESS)
s3d.join(base, boss)
s3d.chamfer(base, CHAMFER_DISTANCE)
s3d.hole(base, HOLE_DIAMETER, on=(BOSS_OFFSET_X, 0))
upper_bore = s3d.at(s3d.cylinder("upper mounting bore", MOUNT_HOLE_DIAMETER, 2 * CLAMP_LENGTH), x=0, y=0, z=CLAMP_THICKNESS + BOSS_HEIGHT / 2, ry=90)
lower_bore = s3d.at(s3d.cylinder("lower mounting bore", MOUNT_HOLE_DIAMETER, 2 * CLAMP_LENGTH), x=0, y=0, z=CLAMP_THICKNESS / 2, ry=90)
s3d.cut(base, upper_bore, lower_bore)
RIB_CUT_DEPTH = CLAMP_THICKNESS / 2
rib_tool = s3d.at(s3d.box("rib cut", RIB_WIDTH, RIB_THICKNESS, RIB_CUT_DEPTH + CLAMP_LENGTH), z=CLAMP_THICKNESS + BOSS_HEIGHT - RIB_CUT_DEPTH / 2)
rib_frames = s3d.grid(NUM_RIBS, 1, RIB_PITCH).move(x=RIB_START_X + (NUM_RIBS - 1) * RIB_PITCH / 2)
ribs = s3d.at(rib_tool, on=rib_frames)
s3d.cut(base, ribs)