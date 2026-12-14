import sand3d as s3d

BAR_WIDTH = 12.7
BAR_LENGTH = 63.5
ROD_LENGTH = 127.0
ROD_RADIUS = 6.35
HOLE_RADIUS = 3.175

bar = s3d.at(s3d.box("SquareBar", BAR_LENGTH, BAR_WIDTH, BAR_WIDTH), x=-63.5)
rod = s3d.at(s3d.cylinder("RoundExtension", ROD_RADIUS * 2, ROD_LENGTH), x=-31.75, z=BAR_WIDTH / 2, ry=90)
s3d.join(bar, rod)
s3d.hole(bar, HOLE_RADIUS * 2, on=[(-82.55, 0), (-44.45, 0)])