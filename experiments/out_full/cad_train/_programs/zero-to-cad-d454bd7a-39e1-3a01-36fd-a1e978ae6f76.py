import sand3d as s3d

SIZE = 20
HEIGHT = 10
WALL = 0.5

tray = s3d.extrude("Tray", s3d.rect(SIZE + 2 * WALL, SIZE + 2 * WALL), HEIGHT + WALL)
opening = s3d.at(s3d.extrude("opening", s3d.rect(SIZE, SIZE), HEIGHT), z=WALL)
s3d.cut(tray, opening)