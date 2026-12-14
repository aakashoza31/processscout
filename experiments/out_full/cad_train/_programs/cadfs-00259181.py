import sand3d as s3d

OUTER = 101.6
DEPTH = 25.4
WALL = 6.35
CORNER = 9.0
OUTER_PROFILE = s3d.rect(OUTER, OUTER, r=CORNER)
INNER_PROFILE = s3d.rect(OUTER - 2 * WALL, OUTER - 2 * WALL, r=CORNER - WALL)
FRAME = s3d.extrude("frame", OUTER_PROFILE, DEPTH)
OPENING = s3d.extrude("opening", INNER_PROFILE, DEPTH)
s3d.cut(FRAME, OPENING)
# Orient the plate so its broad square opening faces forward and depth lies along Y.
s3d.transform(FRAME, rx=90, z=0)
s3d.at(FRAME, z=-DEPTH / 2)
