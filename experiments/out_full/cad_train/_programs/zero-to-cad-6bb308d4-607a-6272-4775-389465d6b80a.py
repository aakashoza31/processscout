import sand3d as s3d

CHANNEL_LENGTH = 80.0
WALL_HEIGHT = 20.0
RADIUS = 15.0
WALL_THICKNESS = 1.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 10.0
HOLE_COUNT = 5
CHAMFER_SIZE = 0.5

outer_profile = s3d.poly([(-RADIUS, 0), (RADIUS, 0), (RADIUS, WALL_HEIGHT), s3d.arc(center=(0, WALL_HEIGHT), r=RADIUS, start=0, end=180), (-RADIUS, 0)])
inner_radius = RADIUS - WALL_THICKNESS
inner_profile = s3d.poly([(-inner_radius, WALL_THICKNESS), (inner_radius, WALL_THICKNESS), (inner_radius, WALL_HEIGHT), s3d.arc(center=(0, WALL_HEIGHT), r=inner_radius, start=0, end=180), (-inner_radius, WALL_THICKNESS)])
channel = s3d.extrude("Channel", outer_profile, CHANNEL_LENGTH, both=True)
channel = s3d.at(channel, rx=90)
cavity = s3d.extrude("Cavity", inner_profile, CHANNEL_LENGTH - 2 * WALL_THICKNESS, both=True)
cavity = s3d.at(cavity, rx=90)
s3d.cut(channel, cavity)
hole_frames = s3d.grid(HOLE_COUNT, 1, HOLE_SPACING, on=s3d.Frame((0, 0, WALL_HEIGHT / 2), normal=(1, 0, 0)))
s3d.hole(channel, HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(channel, CHAMFER_SIZE)