import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_LENGTH = 80.0
PLATE_THICKNESS = 5.0
BOSS_SIZE = 30.0
BOSS_HEIGHT = 10.0
CHAMFER_DIST = 2.0
HOLE_DIA = 5.0
HOLE_OFFSET = 12.0
RIB_THICKNESS = 3.0
RIB_WIDTH = 10.0
FILLET_RADIUS = 1.0

base = s3d.at(s3d.extrude("base", s3d.rect(PLATE_WIDTH, PLATE_LENGTH, chamfer=CHAMFER_DIST), PLATE_THICKNESS), z=RIB_THICKNESS)
s3d.chamfer(base, FILLET_RADIUS, angle=30)
boss = s3d.at(s3d.extrude("boss", s3d.rect(BOSS_SIZE, BOSS_SIZE, chamfer=CHAMFER_DIST), BOSS_HEIGHT), z=RIB_THICKNESS)
s3d.chamfer(boss, FILLET_RADIUS, angle=30)
s3d.join(base, boss)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_LENGTH, RIB_THICKNESS), x=-PLATE_WIDTH / 4)
rib_pair = s3d.at(s3d.copy(ribs), x=PLATE_WIDTH / 4)
s3d.join(base, ribs, rib_pair)
hole_frames = s3d.grid(2, 2, PLATE_WIDTH - 2 * HOLE_OFFSET, PLATE_LENGTH - 2 * HOLE_OFFSET, on=base.face("top"))
s3d.hole(base, HOLE_DIA, depth=PLATE_THICKNESS + BOSS_HEIGHT + 2 * PLATE_THICKNESS, on=hole_frames)