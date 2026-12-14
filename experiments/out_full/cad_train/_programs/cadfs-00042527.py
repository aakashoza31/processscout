import sand3d as s3d

PLATE_HALF_WIDTH = 7.0
OUTER_HALF_WIDTH = 10.0
TOP_HEIGHT = 18.0
SHOULDER_HEIGHT = 15.0
BOTTOM_HEIGHT = -21.0
RIGHT_LEG_BOTTOM = 0.0
DEPTH = 18.0
TOP_CORNER_RADIUS = 3.0
HOLE_RADIUS = 2.2
RECESS_RADIUS = 2.95
RECESS_DEPTH = 1.0
HOLE_SPACING = 6.0

profile = s3d.poly([
    (OUTER_HALF_WIDTH, RIGHT_LEG_BOTTOM + 1.5),
    (OUTER_HALF_WIDTH, SHOULDER_HEIGHT + 1.5),
    s3d.arc(center=(PLATE_HALF_WIDTH, SHOULDER_HEIGHT + 1.5), r=TOP_CORNER_RADIUS, start=0, end=90),
    (-PLATE_HALF_WIDTH, TOP_HEIGHT + 1.5),
    s3d.arc(center=(-PLATE_HALF_WIDTH, SHOULDER_HEIGHT + 1.5), r=TOP_CORNER_RADIUS, start=90, end=180),
    (-OUTER_HALF_WIDTH, BOTTOM_HEIGHT + 1.5),
    (-PLATE_HALF_WIDTH, BOTTOM_HEIGHT + 1.5),
    (-PLATE_HALF_WIDTH, SHOULDER_HEIGHT + 1.5),
    (PLATE_HALF_WIDTH, SHOULDER_HEIGHT + 1.5),
    (PLATE_HALF_WIDTH, RIGHT_LEG_BOTTOM + 1.5),
])
body = s3d.extrude("Bracket", profile, DEPTH)

lower_frames = [
    s3d.Frame((-OUTER_HALF_WIDTH, -18.0 + 1.5, DEPTH / 2)),
    s3d.Frame((-OUTER_HALF_WIDTH, -12.0 + 1.5, DEPTH / 2)),
    s3d.Frame((-OUTER_HALF_WIDTH, -12.0 + 1.5, DEPTH / 2 - HOLE_SPACING)),
    s3d.Frame((-OUTER_HALF_WIDTH, -12.0 + 1.5, DEPTH / 2 + HOLE_SPACING)),
]
# Orient each drill frame across the plate thickness.
lower_frames = [s3d.Frame(f.origin, normal=(1, 0, 0), up=(0, 0, 1)) for f in lower_frames]
s3d.hole(body, 2 * HOLE_RADIUS, on=lower_frames)
left_recess_frames = [s3d.Frame((-OUTER_HALF_WIDTH, y, z), normal=(-1, 0, 0), up=(0, 0, 1)) for y, z in [(-16.5, 9), (-10.5, 9), (-10.5, 3), (-10.5, 15)]]
right_recess_frames = [s3d.Frame((OUTER_HALF_WIDTH, y, z), normal=(1, 0, 0), up=(0, 0, 1)) for y, z in [(-16.5, 9), (-10.5, 9), (-10.5, 3), (-10.5, 15)]]
s3d.hole(body, 2 * HOLE_RADIUS, on=left_recess_frames, cbore=(2 * RECESS_RADIUS, RECESS_DEPTH))
s3d.hole(body, 2 * HOLE_RADIUS, on=right_recess_frames, cbore=(2 * RECESS_RADIUS, RECESS_DEPTH))

leg_frames = [
    s3d.Frame((OUTER_HALF_WIDTH, y + 1.5, z), normal=(1, 0, 0), up=(0, 0, 1))
    for y, z in [(9.0, 3.0), (9.0, 9.0), (9.0, 15.0), (3.0, 9.0)]
]
s3d.hole(body, 2 * HOLE_RADIUS, on=leg_frames, cbore=(2 * RECESS_RADIUS, RECESS_DEPTH))