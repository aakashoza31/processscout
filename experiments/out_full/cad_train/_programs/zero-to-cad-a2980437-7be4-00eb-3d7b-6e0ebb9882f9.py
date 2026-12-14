import sand3d as s3d

WIDTH = 80.0
HEIGHT = 100.0
THICKNESS = 2.0
WALL_THICKNESS = 1.5
CHAMFER_SIZE = 0.5
SLAT_COUNT = 4
SLAT_WIDTH = 3.0
BRACKET_SIZE = 15.0
BRACKET_THICKNESS = 4.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 3.0

INNER_WIDTH = WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = HEIGHT - 2 * WALL_THICKNESS

frame = s3d.extrude("Vent grille", s3d.rect(WIDTH, HEIGHT), THICKNESS)
inner = s3d.at(s3d.extrude("Interior", s3d.rect(INNER_WIDTH, INNER_HEIGHT), THICKNESS + 0.2), z=-0.1)
s3d.cut(frame, inner)
s3d.chamfer(frame, CHAMFER_SIZE, edges="top bottom")

offset_x = WIDTH / 2 - BRACKET_SIZE / 2 - WALL_THICKNESS
offset_y = HEIGHT / 2 - BRACKET_SIZE / 2 - WALL_THICKNESS
bracket_frames = [
    s3d.Frame((offset_x, offset_y, 0)),
    s3d.Frame((-offset_x, offset_y, 0)),
    s3d.Frame((offset_x, -offset_y, 0)),
    s3d.Frame((-offset_x, -offset_y, 0)),
]
brackets = s3d.at(s3d.extrude("Mounting bracket", s3d.rect(BRACKET_SIZE, BRACKET_SIZE), BRACKET_THICKNESS), on=bracket_frames)
s3d.join(frame, brackets)

hole_x = offset_x - BRACKET_SIZE / 2 + MOUNT_HOLE_OFFSET
hole_y = offset_y - BRACKET_SIZE / 2 + MOUNT_HOLE_OFFSET
far_x = offset_x + BRACKET_SIZE / 2 - MOUNT_HOLE_OFFSET
far_y = offset_y + BRACKET_SIZE / 2 - MOUNT_HOLE_OFFSET
hole_points = [
    (hole_x, hole_y), (far_x, far_y),
    (-hole_x, hole_y), (-far_x, far_y),
    (hole_x, -hole_y), (far_x, -far_y),
    (-hole_x, -hole_y), (-far_x, -far_y),
]
s3d.hole(frame, MOUNT_HOLE_DIA, on=hole_points)