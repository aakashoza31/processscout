import sand3d as s3d

LEFT_X = -144.45
WIDTH = 75.0
HEIGHT = 20.0
WALL = 2.0
OUTER_RADIUS = 4.0
INNER_RADIUS = OUTER_RADIUS - WALL
LENGTH = 250.0
OFFSET = 25.0

right_x = LEFT_X + WIDTH
left_center_x = LEFT_X + OUTER_RADIUS
right_center_x = right_x - OUTER_RADIUS
inner_left_x = LEFT_X + WALL
inner_right_x = right_x - WALL

profile = s3d.poly([
    (LEFT_X, 0),
    (LEFT_X, HEIGHT - OUTER_RADIUS),
    s3d.arc(center=(left_center_x, HEIGHT - OUTER_RADIUS), r=OUTER_RADIUS, start=180, end=90),
    (right_center_x, HEIGHT),
    s3d.arc(center=(right_center_x, HEIGHT - OUTER_RADIUS), r=OUTER_RADIUS, start=90, end=0),
    (right_x, 0),
    (inner_right_x, 0),
    (inner_right_x, HEIGHT - OUTER_RADIUS),
    s3d.arc(center=(right_center_x, HEIGHT - OUTER_RADIUS), r=INNER_RADIUS, start=0, end=90),
    (left_center_x, HEIGHT - WALL),
    s3d.arc(center=(left_center_x, HEIGHT - OUTER_RADIUS), r=INNER_RADIUS, start=90, end=180),
    (inner_left_x, 0),
])
channel = s3d.extrude("U_section", profile, LENGTH)
s3d.at(channel, x=LEFT_X + WIDTH / 2, y=0, z=0)
s3d.transform(channel, x=-(LEFT_X + WIDTH / 2), y=0, z=0)