import sand3d as s3d
BASE_WIDTH = 914.4
BASE_DEPTH = 914.4
BASE_HEIGHT = 838.2
STUD_RADIUS = 121.92
STUD_HEIGHT = 30.48
WALL_DEPTH = 88.66
WALL_HEIGHT = 243.84
WALL_Y = 412.87

# STUD_CENTERS are source stud-center coordinates translated by the base center, in mm.
STUD_CENTERS = [(201.17, 142.57), (-192.17, 157.76), (211.80, -240.13), (-202.80, -237.09)]

part = s3d.box("Part", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
wall = s3d.at(s3d.extrude("Wall", s3d.rect(BASE_WIDTH, WALL_DEPTH), WALL_HEIGHT), y=WALL_Y, z=BASE_HEIGHT)

def stud(x, y):
    return s3d.at(s3d.cylinder("Stud", 2 * STUD_RADIUS, STUD_HEIGHT), x=x, y=y, z=BASE_HEIGHT)

s3d.join(part, stud(*STUD_CENTERS[0]), stud(*STUD_CENTERS[1]), stud(*STUD_CENTERS[2]), stud(*STUD_CENTERS[3]))