import sand3d as s3d

BASE_RADIUS = 40.0
BASE_THICKNESS = 10.0
WALL_THICKNESS = 5.0
CHAMFER_DISTANCE = 1.5
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 15.0
HOLE_DIAMETER = 6.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0

base = s3d.extrude("base", s3d.polygon(6, BASE_RADIUS), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)
slots = s3d.at(s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS + CHAMFER_DISTANCE * 2), on=s3d.ring(6, BASE_RADIUS - WALL_THICKNESS - SLOT_WIDTH / 2), z=-CHAMFER_DISTANCE)
s3d.cut(base, slots)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
