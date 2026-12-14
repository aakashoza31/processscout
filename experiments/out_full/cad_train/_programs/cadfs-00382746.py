import sand3d as s3d

WIDTH = 38.1
HEIGHT = 31.75
DEPTH = 25.4
TOP_LEFT = 12.38
TOP_RIGHT = 23.83

body = s3d.extrude("TrapezoidalSolid", s3d.poly([(-WIDTH / 2, 0), (WIDTH / 2, 0), (TOP_RIGHT - WIDTH / 2, HEIGHT), (TOP_LEFT - WIDTH / 2, HEIGHT)]), DEPTH)