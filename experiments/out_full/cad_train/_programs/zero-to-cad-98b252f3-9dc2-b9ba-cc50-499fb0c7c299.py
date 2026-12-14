import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 8.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.8
SLOT_WIDTH = 5.0
SLOT_HEIGHT = 20.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 8.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 5.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 4.0
RIB_SPACING = 12.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_RADIUS), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
slot_frames = [base.face("top").move(y=-BASE_WIDTH / 3), base.face("top"), base.face("top").move(y=BASE_WIDTH / 3)]
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=BASE_THICKNESS, on=slot_frames)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, BASE_LENGTH - 2 * HOLE_OFFSET, BASE_WIDTH - 2 * HOLE_OFFSET))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
ribs = s3d.at(s3d.box("Ribs", BASE_LENGTH - 2 * HOLE_OFFSET, RIB_THICKNESS, RIB_HEIGHT), on=[s3d.Frame((0, -RIB_SPACING, 0)), s3d.Frame((0, 0, 0)), s3d.Frame((0, RIB_SPACING, 0))], z=-RIB_HEIGHT)
s3d.join(base, ribs)