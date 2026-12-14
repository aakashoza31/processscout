import sand3d as s3d

CHANNEL_LENGTH = 100.0
CHANNEL_WIDTH = 40.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 3.0
INNER_FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0

inner_width = CHANNEL_WIDTH - 2 * WALL_THICKNESS
floor_z = WALL_THICKNESS
arc_center_z = floor_z + INNER_FILLET_RADIUS
cavity_profile = [(-inner_width / 2, CHANNEL_HEIGHT + WALL_THICKNESS), (inner_width / 2, CHANNEL_HEIGHT + WALL_THICKNESS), (inner_width / 2, arc_center_z), s3d.arc(center=(inner_width / 2 - INNER_FILLET_RADIUS, arc_center_z), r=INNER_FILLET_RADIUS, start=0, end=-90), (inner_width / 2 - INNER_FILLET_RADIUS, floor_z), (-inner_width / 2 + INNER_FILLET_RADIUS, floor_z), s3d.arc(center=(-inner_width / 2 + INNER_FILLET_RADIUS, arc_center_z), r=INNER_FILLET_RADIUS, start=-90, end=-180)]
channel = s3d.box("Channel", CHANNEL_LENGTH, CHANNEL_WIDTH, CHANNEL_HEIGHT)
cavity = s3d.extrude("Channel cavity", cavity_profile, CHANNEL_LENGTH + 2 * WALL_THICKNESS, on=s3d.Frame((0, -CHANNEL_LENGTH / 2 - WALL_THICKNESS, 0), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.cut(channel, cavity)
s3d.hole(channel, HOLE_DIAMETER, depth=CHANNEL_HEIGHT + 2 * WALL_THICKNESS, on=s3d.grid(4, 1, HOLE_SPACING).move(z=CHANNEL_HEIGHT / 2))