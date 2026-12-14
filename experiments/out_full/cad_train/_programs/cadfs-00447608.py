import sand3d as s3d

BAR_WIDTH = 19.05
BAR_HEIGHT = 63.5
BAR_LENGTH = 571.5
EXTRUDE_OFFSET = 25.4
CHAMFER_WIDTH = 25.4
HOLE_DIAMETER = 25.4
HOLE_INSET = 76.2
HOLE_HEIGHT = BAR_HEIGHT / 2

bar = s3d.extrude("bar", s3d.poly([(-BAR_WIDTH / 2, -BAR_LENGTH / 2), (BAR_WIDTH / 2, -BAR_LENGTH / 2), (BAR_WIDTH / 2, BAR_LENGTH / 2), (-BAR_WIDTH / 2, BAR_LENGTH / 2), (-BAR_WIDTH / 2, BAR_LENGTH / 2 - CHAMFER_WIDTH)]), BAR_HEIGHT)
bar = s3d.at(bar, y=BAR_HEIGHT / 2, z=BAR_LENGTH / 2, rx=90)
s3d.hole(bar, HOLE_DIAMETER, on=[s3d.Frame((-BAR_WIDTH / 2, 0, HOLE_INSET), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((-BAR_WIDTH / 2, 0, BAR_LENGTH - HOLE_INSET), normal=(1, 0, 0), up=(0, 0, 1))])