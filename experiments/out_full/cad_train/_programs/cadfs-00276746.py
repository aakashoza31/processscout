import sand3d as s3d

WIDTH = 55.0
HEIGHT = 35.0
DEPTH = 50.0
HOLE_RADIUS = 7.5
WALL_THICKNESS = 2.5

part = s3d.box("ShelledPart", WIDTH, HEIGHT, DEPTH)
cavity = s3d.at(s3d.box("Cavity", WIDTH - 2.0 * WALL_THICKNESS, HEIGHT - 2.0 * WALL_THICKNESS, DEPTH - WALL_THICKNESS), z=WALL_THICKNESS)
part = s3d.cut(part, cavity)
s3d.hole(part, 2.0 * HOLE_RADIUS, on=(0, 0))