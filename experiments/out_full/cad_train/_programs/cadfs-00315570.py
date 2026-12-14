import sand3d as s3d
END_CENTER = 27.25
PLATE_END_RADIUS = 5.0
PLATE_HALF_WIDTH = END_CENTER + PLATE_END_RADIUS
PLATE_THICKNESS = 1.0
HOLE_RADIUS = 1.75
BODY_HALF_WIDTH = 25.0
BODY_HALF_DEPTH = 7.5
BODY_HEIGHT = 46.0
BOSS_HALF_WIDTH = 15.0
BOSS_BOTTOM = 11.0
BOSS_TOP = 37.0
BOSS_HALF_DEPTH = 35.0 / 2.0
BOSS_CORNER_RADIUS = 5.0

plate = s3d.extrude("mounting plate", s3d.slot(2 * END_CENTER + 2 * PLATE_END_RADIUS, 2 * PLATE_END_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, 2 * END_CENTER))
body = s3d.at(s3d.box("body", 2 * BODY_HALF_WIDTH, 2 * BODY_HALF_DEPTH, BODY_HEIGHT), z=PLATE_THICKNESS)
s3d.join(body, plate)
boss_frame = s3d.Frame((0, BOSS_HALF_DEPTH, (BOSS_BOTTOM + BOSS_TOP) / 2), normal=(0, -1, 0), up=(0, 0, 1))
boss = s3d.extrude("boss", s3d.rect(2 * BOSS_HALF_WIDTH, BOSS_TOP - BOSS_BOTTOM, r=BOSS_CORNER_RADIUS), 2 * BOSS_HALF_DEPTH, on=boss_frame)
s3d.join(body, boss)