import sand3d as s3d

OUTER_RADIUS = 30.0
RIM_WIDTH = 4.0
RIM_HEIGHT = 4.0
BASE_THICKNESS = 5.0
HOLE_DIAMETER = 3.0
FILLET_RADIUS = 0.7
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_COUNT = 4
NOTCH_WIDTH = 3.0
NOTCH_DEPTH = 1.5

INNER_RADIUS = OUTER_RADIUS - RIM_WIDTH
TOTAL_HEIGHT = BASE_THICKNESS + RIM_HEIGHT
MOUNT_RADIUS = OUTER_RADIUS - RIM_WIDTH / 2.0

part = s3d.cylinder("Base and rim", 2 * OUTER_RADIUS, BASE_THICKNESS)
rim_outer = s3d.at(s3d.cylinder("Rim", 2 * OUTER_RADIUS, RIM_HEIGHT), z=BASE_THICKNESS)
rim_tool = s3d.at(s3d.cylinder("Rim inner tool", 2 * INNER_RADIUS, RIM_HEIGHT + 2), z=BASE_THICKNESS - 1)
s3d.cut(rim_outer, rim_tool)
s3d.join(part, rim_outer)
s3d.hole(part, HOLE_DIAMETER, depth=TOTAL_HEIGHT)
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_RADIUS))
notch = s3d.at(s3d.box("Bottom notch tool", NOTCH_WIDTH, NOTCH_DEPTH, NOTCH_DEPTH), z=0)
s3d.cut(part, notch)
s3d.soften(part, FILLET_RADIUS, angle=30)