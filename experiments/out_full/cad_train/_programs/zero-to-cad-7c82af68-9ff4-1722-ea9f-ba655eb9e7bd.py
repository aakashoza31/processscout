import sand3d as s3d

WIDTH = 60.0
HEIGHT = 40.0
THICKNESS = 10.0
BOSS_WIDTH = 30.0
BOSS_HEIGHT = 20.0
BOSS_THICKNESS = 8.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 28.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 45.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 0.8
RIB_WIDTH = 6.0
RIB_HEIGHT = 10.0
RIB_SPACING = 12.0

base = s3d.extrude("Base", s3d.poly([(-WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, HEIGHT / 2 - 10), (WIDTH / 2 - 10, HEIGHT / 2), (-WIDTH / 2, HEIGHT / 2)]), THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="side")

boss = s3d.extrude("Boss", s3d.rect(BOSS_WIDTH, BOSS_HEIGHT), BOSS_THICKNESS)
boss = s3d.at(boss, z=THICKNESS)
s3d.chamfer(boss, CHAMFER_DIST)
s3d.pocket(boss, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=BOSS_THICKNESS + 0.2, on=boss.face("top"))
s3d.join(base, boss)

ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, HEIGHT - 20), 2), on=s3d.grid(4, 1, RIB_SPACING))
s3d.join(base, ribs)

s3d.hole(base, MOUNT_HOLE_DIA, depth=THICKNESS + 0.2, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, HEIGHT - 24))
