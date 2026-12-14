import sand3d as s3d

BAR_LENGTH = 800
BAR_HEIGHT = 100
BAR_DEPTH = 40
HOLE_DIAMETER = 5
HOLE_Y_OFFSET = 30
HOLE_X_SPACING = 30

bar = s3d.box("PerforatedBar", BAR_LENGTH, BAR_HEIGHT, BAR_DEPTH)
s3d.hole(bar, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_X_SPACING * 2, HOLE_Y_OFFSET * 2).move(x=-100))
s3d.hole(bar, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_X_SPACING * 2, HOLE_Y_OFFSET * 2).move(x=0))
s3d.hole(bar, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_X_SPACING * 2, HOLE_Y_OFFSET * 2).move(x=350))