import sand3d as s3d

CHANNEL_LENGTH = 90.0
CHANNEL_HEIGHT = 40.0
CHANNEL_WIDTH = 20.0
WALL_THICKNESS = 1.5
RIB_HEIGHT = 25.0
RIB_THICKNESS = 5.0
RIB_OUTWARD = 8.0
RIB_OFFSET_FROM_START = 15.0
BOSS_DIAMETER = 12.0
BOSS_DEPTH = 6.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 5
HOLE_SPACING = 12.0
CHAMFER_SIZE = 0.2

base = s3d.extrude("Base", s3d.rect(CHANNEL_LENGTH, CHANNEL_HEIGHT, chamfer=CHAMFER_SIZE), CHANNEL_WIDTH)
cavity = s3d.box("Cavity", CHANNEL_LENGTH - 2 * WALL_THICKNESS, CHANNEL_HEIGHT - 2 * WALL_THICKNESS, CHANNEL_WIDTH - 2 * WALL_THICKNESS)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(base, cavity)
rib = s3d.box("Side_Rib", RIB_HEIGHT, RIB_THICKNESS, RIB_OUTWARD)
s3d.at(rib, x=-CHANNEL_LENGTH / 2 + RIB_OFFSET_FROM_START, y=CHANNEL_HEIGHT / 2, z=0)
s3d.join(base, rib)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_DEPTH)
s3d.at(boss, y=WALL_THICKNESS, z=0)
s3d.join(base, boss)
end_wall = s3d.Frame((CHANNEL_LENGTH / 2, 0, CHANNEL_WIDTH / 2), normal=(1, 0, 0), up=(0, 0, 1))
hole_frames = s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING, on=end_wall)
s3d.hole(base, HOLE_DIAMETER, depth=CHANNEL_WIDTH, on=hole_frames)