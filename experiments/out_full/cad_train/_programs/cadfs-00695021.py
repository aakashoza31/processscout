import sand3d as s3d

WIDTH = 134.53
LENGTH = 130.7
HEIGHT = 99.06
WALL = 5.08
HOLE_RADIUS = 5.588
HOLE_SPACING = 19.05
HOLE_COUNT = 7
FIRST_HOLE_X = -59.1
HOLE_Z = 86.52
GROOVE_WIDTH = 127.2032
GROOVE_HEIGHT = 13.716
GROOVE_DEPTH = 2.54

body = s3d.box("Enclosure", WIDTH, LENGTH, HEIGHT)
s3d.pocket(body, s3d.rect(WIDTH - 2 * WALL, LENGTH - 2 * WALL), depth=HEIGHT - WALL, on=body.face("top"))
s3d.hole(body, 2 * HOLE_RADIUS, depth=LENGTH + 2 * WALL, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=FIRST_HOLE_X + 3 * HOLE_SPACING, z=HOLE_Z).turn(ry=90))
groove = s3d.box("Shallow groove", GROOVE_WIDTH, GROOVE_DEPTH, GROOVE_HEIGHT)
s3d.cut(body, s3d.at(s3d.copy(groove), y=-(LENGTH / 2 - GROOVE_DEPTH / 2), z=HOLE_Z - GROOVE_HEIGHT / 2), s3d.at(groove, y=LENGTH / 2 - GROOVE_DEPTH / 2, z=HOLE_Z - GROOVE_HEIGHT / 2))