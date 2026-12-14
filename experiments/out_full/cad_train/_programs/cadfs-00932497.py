import sand3d as s3d

BODY_LENGTH = 45.13
BODY_WIDTH = 2.0 * 4.66
BODY_HEIGHT = 6.0
TOP_HOLE_RADIUS = 1.5
SIDE_HOLE_RADIUS = 2.5
CENTER_SIDE_HOLE_RADIUS = 1.5

body = s3d.box("Body", BODY_LENGTH, BODY_WIDTH, BODY_HEIGHT)
# The top-hole stations are symmetric pairs, each pair separated by 7 mm.
TOP_HOLE_STATIONS = [(-18.065, 0, 0), (-11.065, 0, 0), (11.065, 0, 0), (18.065, 0, 0)]
s3d.hole(body, 2 * TOP_HOLE_RADIUS, on=TOP_HOLE_STATIONS)
# Transverse drill frames have their axes along Y; paired stations are symmetric about X=0.
SIDE_FRAMES = [s3d.Frame((-3.5, 0, 3), normal=(0, 1, 0)), s3d.Frame((3.5, 0, 3), normal=(0, 1, 0))]
s3d.hole(body, 2 * SIDE_HOLE_RADIUS, on=SIDE_FRAMES)
CENTER_FRAME = s3d.Frame((0, 0, 3), normal=(0, 1, 0))
s3d.hole(body, 2 * CENTER_SIDE_HOLE_RADIUS, on=CENTER_FRAME)
