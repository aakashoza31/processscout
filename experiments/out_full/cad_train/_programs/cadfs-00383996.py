import sand3d as s3d

HEIGHT = 16.7
WIDTH = 14.38
DEPTH = 8.89
OFFSET_DISTANCE = 25.4
SHELL_THICKNESS = 2.54

prism = s3d.extrude("TriangularPrism", [(0, 0), (0, HEIGHT), (-WIDTH, HEIGHT)], DEPTH)
s3d.at(prism, x=WIDTH / 2, y=0, z=OFFSET_DISTANCE)