import sand3d as s3d

BAR_WIDTH = 20.0
BAR_HEIGHT = 20.0
BAR_LENGTH = 704.965
HOLE_RADIUS = 3.0
HOLE_DEPTH = 12.0

bar = s3d.box("SquareBar", BAR_WIDTH, BAR_HEIGHT, BAR_LENGTH)
s3d.hole(bar, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=[bar.face("bottom"), bar.face("top")])