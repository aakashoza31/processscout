import sand3d as s3d

BODY_HALF_WIDTH = 22
BODY_HALF_DEPTH = 25
EAR_OUTER_X = 26.5
EAR_INNER_X = 19.5
EAR_OUTER_Y = 29.5
EAR_INNER_Y = 22.5
HEIGHT = 35
WALL_THICKNESS = 2
FLOOR_THICKNESS = 3
HOLE_RADIUS = 2.05
HOLE_X = 23.25
HOLE_Y = 26.25
SLOT_WIDTH = 2.5
SLOT_SPACING = 5
SLOT_COUNT = 6
SLOT_HEIGHT = 1.2

body = s3d.extrude("Tray", s3d.rect(2 * BODY_HALF_WIDTH, 2 * BODY_HALF_DEPTH), HEIGHT)
ear = s3d.extrude("Corner ear", s3d.rect(EAR_OUTER_X - EAR_INNER_X, EAR_OUTER_Y - EAR_INNER_Y), HEIGHT)
ear = s3d.at(ear, x=(EAR_OUTER_X + EAR_INNER_X) / 2, y=(EAR_OUTER_Y + EAR_INNER_Y) / 2)
ear_x = s3d.transform(s3d.copy(ear), mirror="x")
ear_y = s3d.transform(s3d.copy(ear), mirror="y")
ear_xy = s3d.transform(s3d.copy(ear_x), mirror="y")
s3d.join(body, ear, ear_x, ear_y, ear_xy)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(2 * (BODY_HALF_WIDTH - WALL_THICKNESS), 2 * (BODY_HALF_DEPTH - WALL_THICKNESS)), HEIGHT - FLOOR_THICKNESS), z=FLOOR_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.grid(2, 2, 2 * HOLE_X, 2 * HOLE_Y))
notch = s3d.at(s3d.box("Lower wall notch", SLOT_WIDTH, WALL_THICKNESS + 2, SLOT_HEIGHT), y=BODY_HALF_DEPTH - WALL_THICKNESS / 2)
s3d.cut(body, s3d.at(notch, on=s3d.grid(SLOT_COUNT, 1, SLOT_SPACING)))