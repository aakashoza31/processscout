import sand3d as s3d

WIDTH = 177.8
HEIGHT = 139.7
DEPTH = 114.3
CORNER_RADIUS = 25.4
REBATE_WIDTH = 76.2
REBATE_DEPTH = 4.7625
HOLE_RADIUS = 9.525
HOLE_X = 127.0
HOLE_Y_1 = 38.1
HOLE_Y_2 = 101.6

body = s3d.box("Part", WIDTH, HEIGHT, DEPTH)
s3d.fillet(body, CORNER_RADIUS, edges="all")
rebate = s3d.at(s3d.box("End rebate", REBATE_WIDTH, HEIGHT, REBATE_DEPTH), x=-WIDTH / 2 + REBATE_WIDTH / 2, y=0, z=DEPTH - REBATE_DEPTH)
s3d.cut(body, rebate)
s3d.hole(body, HOLE_RADIUS * 2, on=[(HOLE_X - WIDTH / 2, HOLE_Y_1 - HEIGHT / 2), (HOLE_X - WIDTH / 2, HOLE_Y_2 - HEIGHT / 2)], depth=DEPTH)