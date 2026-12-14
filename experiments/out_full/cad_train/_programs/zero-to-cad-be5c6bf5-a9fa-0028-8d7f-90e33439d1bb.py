import sand3d as s3d

OUTER_RADIUS = 40
BLOCK_HEIGHT = 30
STEP_HEIGHT = 10
BORE_DIAM_LOWER = 12
BORE_DIAM_UPPER = 8
FILLET_RADIUS = 2
HOLE_DIAM = 5
HOLE_RADIUS = 25
NOTCH_W = 12
NOTCH_H = 8
NOTCH_DEPTH = 5
BOSS_DIAM = 10
BOSS_H = 6
BOSS_OFFSET = 20

body = s3d.cylinder("Main body", OUTER_RADIUS * 2, BLOCK_HEIGHT)
s3d.hole(body, BORE_DIAM_LOWER, depth=STEP_HEIGHT)
s3d.hole(body, BORE_DIAM_UPPER, depth=BLOCK_HEIGHT - STEP_HEIGHT, on=s3d.Frame((0, 0, STEP_HEIGHT)))
s3d.fillet(body, FILLET_RADIUS, edges="bottom")
s3d.hole(body, HOLE_DIAM, on=s3d.ring(6, HOLE_RADIUS))
notch = s3d.at(s3d.box("Notch cutter", NOTCH_DEPTH, NOTCH_W, NOTCH_H), x=OUTER_RADIUS - NOTCH_DEPTH / 2, y=0, z=BLOCK_HEIGHT / 2 - NOTCH_H / 2)
s3d.cut(body, notch)
boss = s3d.at(s3d.cylinder("Top boss", BOSS_DIAM, BOSS_H), x=BOSS_OFFSET, z=BLOCK_HEIGHT)
s3d.join(body, boss)