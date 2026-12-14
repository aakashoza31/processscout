import sand3d as s3d

WIDTH = 50
HEIGHT = 40
LENGTH = 150
RECESS_LENGTH = 120
RECESS_HEIGHT = 20
RECESS_DEPTH = 10
HOLE_RADIUS = 5
HOLE_POSITION = 134

part = s3d.box("Part", WIDTH, HEIGHT, LENGTH)
s3d.pocket(part, s3d.rect(RECESS_HEIGHT, RECESS_LENGTH), depth=RECESS_DEPTH, on=s3d.Frame((-WIDTH / 2, 0, RECESS_LENGTH / 2), normal=(-1, 0, 0)))
s3d.pocket(part, s3d.rect(RECESS_HEIGHT, RECESS_LENGTH), depth=RECESS_DEPTH, on=s3d.Frame((WIDTH / 2, 0, RECESS_LENGTH / 2), normal=(1, 0, 0)))
s3d.hole(part, 2 * HOLE_RADIUS, on=s3d.Frame((0, 0, HOLE_POSITION), normal=(1, 0, 0)))