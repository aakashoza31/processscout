import sand3d as s3d

BAR_LENGTH = 381.0
BAR_WIDTH = 25.4
BAR_DEPTH = 25.4
HOLE_DIAMETER = 12.7
HOLE_SPACING = 127.0
CHAMFER_WIDTH = 5.08

bar = s3d.box("Chamfered_bar", BAR_LENGTH, BAR_WIDTH, BAR_DEPTH)
s3d.chamfer(bar, CHAMFER_WIDTH, edges="all")
s3d.hole(bar, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).turn(rx=90))