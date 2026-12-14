import sand3d as s3d

PIN_RADIUS = 1.86
PIN_LENGTH = 21.59
CROSS_HOLE_RADIUS = 1.08
CROSS_HOLE_Z = 18.86
CROSS_HOLE_DEPTH = 6.35
BLOCK_WIDTH = 2 * 10.34
BLOCK_DEPTH = 2 * 12.065
BLOCK_HEIGHT = 12.7
PROFILE_DEPTH = 8.89
X_OFFSET = 13.867
Z_OFFSET = 21.59

body = s3d.at(s3d.box("Body", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT), x=X_OFFSET, z=Z_OFFSET)
pin = s3d.at(s3d.cylinder("Pin", 2 * PIN_RADIUS, PIN_LENGTH), x=X_OFFSET, y=0, z=0)
s3d.hole(pin, 2 * CROSS_HOLE_RADIUS, depth=CROSS_HOLE_DEPTH, on=s3d.Frame((X_OFFSET, 0, CROSS_HOLE_Z), normal=(0, 1, 0)))
# Rounded-to-hundredth coordinates of the source side-extension outline, in its XZ plane.
SIDE_PROFILE = [
    (3.52, 33.37),
    (-10.10, 32.47),
    (-17.55, 28.79),
    (-22.32, 23.13),
    (-24.21, 13.88),
    (-20.90, 13.21),
    (-19.19, 21.59),
    (-14.67, 26.41),
    (-7.91, 26.41),
    (4.02, 26.41),
]
profile = s3d.poly(SIDE_PROFILE)
extension = s3d.transform(s3d.extrude("Side extension", profile, PROFILE_DEPTH, both=True), rx=90)
s3d.join(body, extension)