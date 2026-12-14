import sand3d as s3d

LENGTH = 26.0
WIDTH = 12.0
HEIGHT = 8.0
CENTER_HOLE_RADIUS = 1.65
SIDE_HOLE_RADIUS = 1.4
SIDE_HOLE_X = 8.0
SIDE_HOLE_Y = -1.0
GROOVE_DEPTH = 0.6
BOSS_DEPTH = 0.8
BOSS_HALF_LENGTH = 2.52
BOSS_HALF_WIDTH = 1.78

base = s3d.box("Base", LENGTH, WIDTH, HEIGHT)
s3d.hole(base, 2 * CENTER_HOLE_RADIUS)
s3d.hole(base, 2 * SIDE_HOLE_RADIUS, on=[(-SIDE_HOLE_X, SIDE_HOLE_Y), (SIDE_HOLE_X, SIDE_HOLE_Y)])
# The crescent follows the two circular arcs between the lower edge and the crown.
groove_profile = s3d.poly([
    s3d.arc(center=(0, -8.25), r=6.025, start=22.8, end=157.2),
    s3d.arc(center=(0, 0), r=12.024, start=210.5, end=329.5),
])
groove = s3d.extrude("Underside groove", groove_profile, GROOVE_DEPTH)
s3d.cut(base, groove)
pad = s3d.box("Underside pad", 2 * BOSS_HALF_LENGTH, 2 * BOSS_HALF_WIDTH, BOSS_DEPTH)
s3d.at(pad, z=-BOSS_DEPTH)
s3d.join(base, pad)
