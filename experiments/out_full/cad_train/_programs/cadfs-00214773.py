import sand3d as s3d

WIDTH = 70.0
HEIGHT = 130.0
DEPTH = 60.0
WALL = 3.0
HOLE_HEIGHT = 30.0
HOLE_DEPTH_POSITIONS = (10.03, 30.53, 51.03)
HOLE_RADII = (5.0, 2.5, 2.5)

body = s3d.box("Enclosure", WIDTH, HEIGHT, DEPTH)
cavity = s3d.at(s3d.box("Cavity", WIDTH - 2 * WALL, HEIGHT - 2 * WALL, DEPTH - WALL), z=WALL)
s3d.cut(body, cavity)

hole_frames = [s3d.Frame((-WIDTH / 2, HOLE_HEIGHT - HEIGHT / 2, position), normal=(-1, 0, 0)) for position in HOLE_DEPTH_POSITIONS]
s3d.hole(body, 10.0, on=hole_frames[0])
s3d.hole(body, 5.0, on=hole_frames[1])
s3d.hole(body, 5.0, on=hole_frames[2])