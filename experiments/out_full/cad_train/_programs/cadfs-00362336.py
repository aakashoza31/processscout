import sand3d as s3d

BASE_HALF_X = 101.8
BASE_HALF_Y = 94.3
OUTER_HALF_X = 95.0
OUTER_HALF_Y = 87.5
OUTER_CORNER_RADIUS = 3.0
INNER_HALF_X = 93.8
INNER_HALF_Y = 86.3
INNER_CORNER_RADIUS = 10.0
FLANGE_THICKNESS = 1.0
RIM_HEIGHT = 9.5

opening = s3d.rect(2 * INNER_HALF_X, 2 * INNER_HALF_Y, r=INNER_CORNER_RADIUS)
base = s3d.extrude("Flange", s3d.rect(2 * BASE_HALF_X, 2 * BASE_HALF_Y), FLANGE_THICKNESS)
s3d.cut(base, s3d.at(s3d.extrude("Opening cutter", opening, FLANGE_THICKNESS + RIM_HEIGHT + 2), z=-1))
rim = s3d.extrude("Raised rim", s3d.rect(2 * OUTER_HALF_X, 2 * OUTER_HALF_Y, r=OUTER_CORNER_RADIUS), RIM_HEIGHT)
rim = s3d.at(rim, z=FLANGE_THICKNESS)
s3d.cut(rim, s3d.at(s3d.extrude("Rim opening cutter", opening, RIM_HEIGHT + 2), z=FLANGE_THICKNESS - 1))
s3d.join(base, rim)