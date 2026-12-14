import sand3d as s3d

WIDTH = 1828.8
DEPTH = 25.4
HEIGHT_LEFT = 914.4
HEIGHT_RIGHT = 609.6

part = s3d.extrude("ExtrudedProfile", s3d.poly([(-WIDTH / 2, 0), (WIDTH / 2, 0), (WIDTH / 2, HEIGHT_RIGHT), (-WIDTH / 2, HEIGHT_LEFT)]), DEPTH)