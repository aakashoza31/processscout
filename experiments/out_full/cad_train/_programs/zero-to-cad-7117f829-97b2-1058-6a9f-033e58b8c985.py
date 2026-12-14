import sand3d as s3d

BASE_WIDTH = 60.0
BASE_LENGTH = 30.0
BASE_THICKNESS = 4.0
LEG_HEIGHT = 12.0
LEG_WIDTH = 6.0
BEND_RADIUS = 3.0
PILOT_HOLE_DIAMETER = 3.5
PILOT_HOLE_OFFSET = 0.0
CHAMFER = 0.5
FILLET = 2.0

half_width = BASE_WIDTH / 2
leg_top = BASE_THICKNESS + LEG_HEIGHT
bend_top = leg_top + BEND_RADIUS
profile = s3d.poly([
    (-half_width, 0),
    (-half_width, BASE_THICKNESS),
    (-half_width, leg_top),
    s3d.arc(through=(-half_width + BEND_RADIUS, bend_top), to=(-half_width + BEND_RADIUS + LEG_WIDTH, bend_top)),
    (half_width - BEND_RADIUS - LEG_WIDTH, bend_top),
    s3d.arc(through=(half_width - BEND_RADIUS, bend_top), to=(half_width, leg_top)),
    (half_width, BASE_THICKNESS),
    (half_width, 0),
])
clip = s3d.extrude("SpringClip", profile, BASE_LENGTH)
s3d.hole(clip, PILOT_HOLE_DIAMETER, on=(PILOT_HOLE_OFFSET, BASE_THICKNESS / 2))
s3d.chamfer(clip, CHAMFER)