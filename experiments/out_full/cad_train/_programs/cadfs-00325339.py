import sand3d as s3d

RAIL_LENGTH = 100.8
RAIL_THICKNESS = 0.8
RAIL_HEIGHT = 1.4
BAR_WIDTH = 1.6
BAR_PITCH = 3.2
BAR_SPAN = 5.5
BAR_HEIGHT = 0.8

lower = s3d.at(s3d.box("lower_rail", RAIL_LENGTH, RAIL_THICKNESS, RAIL_HEIGHT), y=0)
upper = s3d.at(s3d.box("upper_rail", RAIL_LENGTH, RAIL_THICKNESS, RAIL_HEIGHT), y=3.2)
bars = s3d.at(s3d.box("bars", BAR_WIDTH, BAR_SPAN, BAR_HEIGHT), on=s3d.grid(32, 1, BAR_PITCH), y=1.6)
s3d.join(lower, upper, bars)