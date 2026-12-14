import sand3d as s3d

WIDTH = 78.232
HEIGHT = 78.232
DEPTH = 50.8
WALL_THICKNESS = 2.54
HOLE_RADIUS = 1.8542

box = s3d.box("Hollow enclosure", WIDTH, HEIGHT, DEPTH)
cavity = s3d.at(s3d.box("cavity", WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS, DEPTH), z=WALL_THICKNESS)
s3d.cut(box, cavity)
s3d.hole(box, 2 * HOLE_RADIUS, on=[(-6.05, 28.62), (-2.98, -37.22)], depth=WALL_THICKNESS * 2)