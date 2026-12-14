import sand3d as s3d

WIDTH = 60.0
DEPTH = 40.0
HEIGHT = 30.0
CORNER_RADIUS = 5.0
CHAMFER = 2.0
WALL_THICKNESS = 4.0
BOTTOM_THICKNESS = 3.0
NOTCH_WIDTH = 8.0
MOUNT_SETBACK = 8.0
MOUNT_HOLE_DIAMETER = 4.0
INSERT_DIAMETER = 8.0
INSERT_LENGTH = 20.0

body = s3d.extrude("Socket", s3d.poly([
    (-WIDTH / 2, -DEPTH / 2),
    (WIDTH / 2, -DEPTH / 2),
    (WIDTH / 2, -DEPTH / 2 + DEPTH * 0.6),
    (WIDTH / 2 - NOTCH_WIDTH, -DEPTH / 2 + DEPTH * 0.6),
    (WIDTH / 2 - NOTCH_WIDTH, DEPTH / 2),
    (-WIDTH / 2, DEPTH / 2),
], chamfer=CHAMFER), HEIGHT)
s3d.fillet(body, CORNER_RADIUS, edges="side")
cavity = s3d.box("Cavity", WIDTH - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS, HEIGHT - BOTTOM_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, WIDTH - 2 * MOUNT_SETBACK, DEPTH - 2 * MOUNT_SETBACK))
insert = s3d.at(s3d.cylinder("Insert", INSERT_DIAMETER, INSERT_LENGTH), z=BOTTOM_THICKNESS)