import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 6.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 12.0
RIB_MARGIN = 10.0
NUM_RIBS = 4
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 10.0
FILLET_RADIUS = 0.5
CHAMFER_DIST = 1.0
BOSS_DIA = 12.0
BOSS_HEIGHT = 4.0

spacing = (BASE_LENGTH - 2 * RIB_MARGIN) / (NUM_RIBS - 1)
base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_RADIUS), BASE_THICKNESS)
rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, BASE_WIDTH, r=FILLET_RADIUS), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(NUM_RIBS, 1, spacing), z=BASE_THICKNESS)
s3d.join(base, ribs)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
hole_x = BASE_LENGTH / 2 - MOUNT_HOLE_OFFSET
hole_y = BASE_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(base, MOUNT_HOLE_DIA, on=[(hole_x, hole_y), (-hole_x, hole_y), (-hole_x, -hole_y), (hole_x, -hole_y)])