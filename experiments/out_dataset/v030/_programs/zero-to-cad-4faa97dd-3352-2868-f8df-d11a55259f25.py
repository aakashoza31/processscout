import sand3d as s3d

CUBE_SIZE = 80.0
BOSS_RADIUS = 15.0
BOSS_HEIGHT = 30.0
HOLE_DIAMETER = 6.0
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_OFFSET = 10.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 12.0
RIB_LENGTH = 20.0
POCKET_DEPTH = 20.0
POCKET_MARGIN = 12.0
OVERLAP = 0.5

base_x = -RIB_LENGTH / 2 + OVERLAP / 2
base = s3d.at(s3d.box("base", CUBE_SIZE, CUBE_SIZE, CUBE_SIZE), x=base_x)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=45)
side_frames = [
    s3d.Frame((0, MOUNT_OFFSET, CUBE_SIZE / 2 + MOUNT_OFFSET), normal=(1, 0, 0)),
    s3d.Frame((0, -MOUNT_OFFSET, CUBE_SIZE / 2 + MOUNT_OFFSET), normal=(1, 0, 0)),
    s3d.Frame((MOUNT_OFFSET, 0, CUBE_SIZE / 2 + MOUNT_OFFSET), normal=(0, 1, 0)),
    s3d.Frame((-MOUNT_OFFSET, 0, CUBE_SIZE / 2 + MOUNT_OFFSET), normal=(0, 1, 0)),
]
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=side_frames)

rib = s3d.box("rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, x=CUBE_SIZE / 2 - OVERLAP + RIB_LENGTH / 2 + base_x, z=CUBE_SIZE / 2 - RIB_HEIGHT / 2)
s3d.join(base, rib)

boss = s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
boss = s3d.at(boss, x=base_x, z=CUBE_SIZE - OVERLAP)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, depth=BOSS_HEIGHT, on=s3d.Frame((base_x, 0, CUBE_SIZE - OVERLAP + BOSS_HEIGHT)))

pocket = s3d.box("pocket tool", CUBE_SIZE - 2 * POCKET_MARGIN, CUBE_SIZE - 2 * POCKET_MARGIN, POCKET_DEPTH + CHAMFER_DISTANCE * 2)
pocket = s3d.at(pocket, x=base_x, z=-CHAMFER_DISTANCE)
s3d.cut(base, pocket)
