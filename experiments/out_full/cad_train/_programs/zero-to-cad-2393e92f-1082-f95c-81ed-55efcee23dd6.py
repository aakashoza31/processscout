import sand3d as s3d

LENGTH = 100.0
WIDTH = 80.0
THICKNESS = 10.0
FILLET_RADIUS = 5.0
CHAMFER_DISTANCE = 1.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 12.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_LENGTH = 20.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0
NOTCH_LENGTH = 15.0
NOTCH_DEPTH = 10.0

base = s3d.extrude("Base", s3d.rect(LENGTH, WIDTH, r=FILLET_RADIUS), THICKNESS)
margin = THICKNESS + BOSS_HEIGHT + RIB_HEIGHT
notch = s3d.at(s3d.box("Notch", NOTCH_LENGTH, NOTCH_DEPTH + margin, THICKNESS + margin), x=LENGTH / 2 - NOTCH_LENGTH / 2, y=-WIDTH / 2 + NOTCH_DEPTH / 2 - margin / 2, z=THICKNESS / 2)
s3d.cut(base, notch)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT - CHAMFER_DISTANCE)
boss_top = s3d.at(s3d.cylinder("BossTop", BOSS_DIAMETER - 2 * CHAMFER_DISTANCE, CHAMFER_DISTANCE), z=BOSS_HEIGHT - CHAMFER_DISTANCE)
s3d.join(boss, boss_top)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, LENGTH - 2 * HOLE_OFFSET, WIDTH - 2 * HOLE_OFFSET))
vent_tool = s3d.box("Vent", VENT_SLOT_LENGTH, THICKNESS + margin, VENT_SLOT_WIDTH)
s3d.cut(base, s3d.at(vent_tool, on=s3d.grid(1, 2, 0, WIDTH).move(y=-WIDTH / 2)))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, WIDTH - 2 * HOLE_OFFSET, RIB_HEIGHT), on=s3d.grid(6, 1, RIB_SPACING).move(x=-0.5), z=-RIB_HEIGHT)
s3d.join(base, ribs)
