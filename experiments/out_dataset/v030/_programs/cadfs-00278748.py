import sand3d as s3d

WIDTH = 50.8
HEIGHT = 108.76 - (-57.85)
DEPTH = 50.8
WALL = 3.175
HOLE_DIAMETER = 25.4
CORNER_RADIUS = WIDTH / 2

# The back plate outline spans the origin-centred width, with its tangent bottom at the base.
back_profile = s3d.poly([
    (-WIDTH / 2 + CORNER_RADIUS, 0),
    (WIDTH / 2 - CORNER_RADIUS, 0),
    s3d.arc(center=(0, CORNER_RADIUS), r=CORNER_RADIUS, start=-90, end=90),
    (WIDTH / 2, HEIGHT),
    (-WIDTH / 2, HEIGHT),
])
back = s3d.extrude("Back", back_profile, WALL)

left_wall = s3d.at(s3d.box("LeftWall", WALL, HEIGHT, DEPTH), x=-WIDTH / 2 + WALL / 2, y=HEIGHT / 2, z=0)
right_wall = s3d.at(s3d.box("RightWall", WALL, HEIGHT, DEPTH), x=WIDTH / 2 - WALL / 2, y=HEIGHT / 2, z=0)
bottom_wall = s3d.at(s3d.box("BottomWall", WIDTH, WALL, DEPTH), y=WALL / 2, z=0)
channel = s3d.join(back, left_wall, right_wall, bottom_wall)
s3d.hole(channel, HOLE_DIAMETER, on=(-WIDTH/2 + 26.9875, 25.4))