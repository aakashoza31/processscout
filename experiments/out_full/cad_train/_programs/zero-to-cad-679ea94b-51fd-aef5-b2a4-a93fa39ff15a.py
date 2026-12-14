import sand3d as s3d

FLANGE_WIDTH = 80.0
FLANGE_HEIGHT = 50.0
FLANGE_THICKNESS = 8.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 20.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_OFFSET = 30.0
RIB_WIDTH = 10.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = FLANGE_THICKNESS
CHAMFER_DISTANCE = 1.0

base = s3d.extrude("flange", s3d.rect(FLANGE_WIDTH, FLANGE_HEIGHT, chamfer=CHAMFER_DISTANCE), FLANGE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=FLANGE_THICKNESS / 2)
base = s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, FLANGE_WIDTH - 2 * MOUNT_HOLE_OFFSET).move(y=FLANGE_HEIGHT / 2 - MOUNT_HOLE_OFFSET))

rib_y = -FLANGE_HEIGHT / 2 + RIB_THICKNESS / 2

def rib(x):
    piece = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS, chamfer=CHAMFER_DISTANCE), RIB_HEIGHT)
    return s3d.at(piece, x=x, y=rib_y, z=FLANGE_THICKNESS / 2)

ribs = [rib(-FLANGE_WIDTH / 4), rib(FLANGE_WIDTH / 4)]
s3d.join(base, ribs)