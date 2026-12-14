import sand3d as s3d

HANDLE_LENGTH = 80.0
HANDLE_WIDTH = 30.0
HANDLE_HEIGHT = 15.0
CORNER_RADIUS = 3.0
HOLE_DIAMETER = 10.0
SLOT_DEPTH = 4.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 6.0
CHAMFER_SIZE = 0.5

body = s3d.extrude("handle", s3d.rect(HANDLE_WIDTH, HANDLE_HEIGHT, r=CORNER_RADIUS), HANDLE_LENGTH, on=s3d.Frame((-HANDLE_LENGTH / 2, 0, HANDLE_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((-HANDLE_LENGTH / 2, 0, HANDLE_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=0, y=0, z=HANDLE_HEIGHT)
s3d.join(body, boss)
s3d.pocket(body, s3d.rect(HANDLE_LENGTH / 2, HANDLE_HEIGHT / 2), depth=SLOT_DEPTH + CHAMFER_SIZE, on=s3d.Frame((0, HANDLE_WIDTH / 2, HANDLE_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.pocket(body, s3d.rect(HANDLE_LENGTH / 2, HANDLE_HEIGHT / 2), depth=SLOT_DEPTH + CHAMFER_SIZE, on=s3d.Frame((0, -HANDLE_WIDTH / 2, HANDLE_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.chamfer(body, CHAMFER_SIZE, angle=15.0)