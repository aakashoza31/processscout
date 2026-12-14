import sand3d as s3d

WIDTH = 1798
RIGHT_HEIGHT = 2370
LEFT_HEIGHT = 1342
DEPTH = 75

panel = s3d.extrude("Trapezoidal prism", s3d.poly([(-WIDTH / 2, -LEFT_HEIGHT / 2), (WIDTH / 2, -LEFT_HEIGHT / 2), (WIDTH / 2, RIGHT_HEIGHT - LEFT_HEIGHT / 2), (-WIDTH / 2, LEFT_HEIGHT / 2)]), DEPTH)