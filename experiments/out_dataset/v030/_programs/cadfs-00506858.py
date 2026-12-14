import sand3d as s3d

WIDTH = 14.63 - (-29.82)
HEIGHT = (-8.22) - (-33.62)
DEPTH = 25.4
WALL = 2.54
HOLE_DIAMETER = 3.175
X_MIN = -29.82
Z_MIN = -33.62
TOP_HOLE_X = [-17.12, 1.93]
BACK_HOLE_X = [-12.89, -21.36]

part = s3d.box("ShelledBody", WIDTH, DEPTH, HEIGHT)
inner_width = WIDTH - 2 * WALL
inner_height = HEIGHT - 2 * WALL
inner_depth = DEPTH - WALL
cavity = s3d.at(s3d.box("Cavity", inner_width, inner_depth + 0.002, inner_height), y=-WALL / 2 + 0.001, z=WALL)
s3d.cut(part, cavity)
# Hole coordinates are the measured sketch locations, translated to the centered part.
top_hole_points = [(x - (X_MIN + WIDTH / 2), -18.38 - Z_MIN - DEPTH / 2) for x in TOP_HOLE_X]
s3d.hole(part, HOLE_DIAMETER, on=top_hole_points, depth=WALL + 2)
back = s3d.bbox(part, "+Y")
back_hole_frames = [back.move(x=x - (X_MIN + WIDTH / 2), z=16.99 - HEIGHT / 2) for x in BACK_HOLE_X]
s3d.hole(part, HOLE_DIAMETER, on=back_hole_frames, depth=WALL + 2)