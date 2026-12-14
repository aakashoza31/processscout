import sand3d as s3d

BASE_RADIUS = 40
BASE_HEIGHT = 10
CUBE_WIDTH = 5
CUBE_DEPTH = 5
CUBE_HEIGHT = 5
CYLINDER_SEGMENTS = 128

part = s3d.at(s3d.cylinder("part", BASE_RADIUS * 2, BASE_HEIGHT), z=CUBE_HEIGHT / 2)
cube = s3d.box("cube", CUBE_WIDTH, CUBE_DEPTH, CUBE_HEIGHT)
s3d.join(part, cube)