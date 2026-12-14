import sand3d as s3d

BASE_RADIUS = 12.5
BASE_DEPTH = 5.0
STEM_BASE_RADIUS = 4.35
STEM_TOP_RADIUS = 2.0
STEM_TOP_X = 8.91
STEM_TOP_Y = -2.0
STEM_TOP_Z = 42.1
GUIDE_MID_X = -0.699
GUIDE_MID_Z = 24.61
GUIDE_BOTTOM_Z = 5.0

base = s3d.cylinder("base", 2 * BASE_RADIUS, BASE_DEPTH)
# Rounded quarter-interval centres of the source quadratic stem centreline.
sections = [
    s3d.at(s3d.circle(2 * STEM_BASE_RADIUS), x=0, y=0, z=GUIDE_BOTTOM_Z),
    s3d.at(s3d.circle(2 * (0.75 * STEM_BASE_RADIUS + 0.25 * STEM_TOP_RADIUS)), x=-1.53, y=-0.5, z=14.23),
    s3d.at(s3d.circle(2 * (0.5 * STEM_BASE_RADIUS + 0.5 * STEM_TOP_RADIUS)), x=GUIDE_MID_X, y=-1, z=GUIDE_MID_Z),
    s3d.at(s3d.circle(2 * (0.25 * STEM_BASE_RADIUS + 0.75 * STEM_TOP_RADIUS)), x=2.62, y=-1.5, z=34.75),
    s3d.at(s3d.circle(2 * STEM_TOP_RADIUS), x=STEM_TOP_X, y=STEM_TOP_Y, z=STEM_TOP_Z),
]
stem = s3d.loft("stem", *sections)
s3d.join(base, stem)