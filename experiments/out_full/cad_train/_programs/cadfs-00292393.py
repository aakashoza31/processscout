import sand3d as s3d

WIDTH = 19.812
STEP = 1.2192
HEIGHT = 2.4384
INNER_LEFT = STEP
INNER_RIGHT = 18.5928
LENGTH = 22.86
END_EXTENSION = STEP

body = s3d.extrude("Stepped extrusion", s3d.poly([(-WIDTH / 2, 0), (-WIDTH / 2, STEP), (INNER_LEFT - WIDTH / 2, STEP), (INNER_LEFT - WIDTH / 2, HEIGHT), (INNER_RIGHT - WIDTH / 2, HEIGHT), (INNER_RIGHT - WIDTH / 2, STEP), (WIDTH / 2, STEP), (WIDTH / 2, 0)]), LENGTH)
extension = s3d.at(s3d.box("End extension", WIDTH, STEP, END_EXTENSION), y=0, z=LENGTH)
s3d.join(body, extension)