import sand3d as s3d

MAIN_RADIUS = 15.875
FRONT_BOSS_RADIUS = 7.9883
FAR_BORE_RADIUS = 8.001
FRONT_HOLE_RADIUS = 2.54
ROD_LENGTH = 850.9
END_OFFSET = 25.4
FRONT_RELIEF_DEPTH = 50.8
FAR_BORE_DEPTH = 53.34
FRONT_HOLE_DEPTH = 12.7

body = s3d.at(s3d.cylinder("Rod", 2 * MAIN_RADIUS, ROD_LENGTH), x=-ROD_LENGTH / 2, ry=90)
relief = s3d.at(s3d.tube("Front relief", 2 * MAIN_RADIUS, 2 * FRONT_BOSS_RADIUS, FRONT_RELIEF_DEPTH), x=-ROD_LENGTH / 2, ry=90)
s3d.cut(body, relief)
s3d.hole(body, 2 * FRONT_HOLE_RADIUS, depth=FRONT_HOLE_DEPTH, on=s3d.Frame((-ROD_LENGTH / 2, 0, 0), normal=(1, 0, 0)))
s3d.hole(body, 2 * FAR_BORE_RADIUS, depth=FAR_BORE_DEPTH, on=s3d.Frame((ROD_LENGTH / 2, 0, 0), normal=(-1, 0, 0)))