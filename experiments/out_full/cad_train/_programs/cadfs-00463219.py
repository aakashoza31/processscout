import sand3d as s3d
OUTER_RADIUS = 17.0
PART_DEPTH = 25.4
HOLE_LEFT = -8.37
HOLE_RIGHT = 8.18
HOLE_FRONT = -7.01
HOLE_BACK = 6.81
part = s3d.extrude("Part", s3d.circle(2 * OUTER_RADIUS), PART_DEPTH)
s3d.pocket(part, s3d.rect(HOLE_RIGHT - HOLE_LEFT, HOLE_BACK - HOLE_FRONT), depth=PART_DEPTH, on=part.face("top").move(x=(HOLE_LEFT + HOLE_RIGHT) / 2, y=(HOLE_FRONT + HOLE_BACK) / 2))