import sand3d as s3d

WIDTH = 88.9
HEIGHT = 193.675
DIAGONAL_X = 50.8
DIAGONAL_Y = 50.8
EXTRUSION_DEPTH = 12.7
EXTRUSION_OFFSET = 25.4

profile = s3d.poly([(-WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2 + DIAGONAL_Y), (-WIDTH / 2 + DIAGONAL_X, HEIGHT / 2), (-WIDTH / 2, HEIGHT / 2)])
s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH, on=s3d.Frame((0, 0, EXTRUSION_OFFSET)))