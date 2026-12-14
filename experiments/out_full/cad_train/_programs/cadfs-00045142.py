import sand3d as s3d

OUTER_WIDTH = 8.0
OUTER_LENGTH = 14.8
BASE_THICKNESS = 0.2
WALL_HEIGHT = 1.4
OUTER_RADIUS = 1.0
INNER_WIDTH = 7.17
INNER_LENGTH = 13.98
INNER_RADIUS = 0.65
OPENING_WIDTH = 3.0
OPENING_LENGTH = 3.34
SLOT_WIDTH = 0.52
SLOT_LENGTH = 2.63
LARGE_SIDE_RADIUS = 0.507
SMALL_SIDE_RADIUS_A = 0.264
SMALL_SIDE_RADIUS_B = 0.184

case = s3d.extrude("case", s3d.rect(OUTER_WIDTH, OUTER_LENGTH, r=OUTER_RADIUS), BASE_THICKNESS + WALL_HEIGHT)
case = s3d.soften(case, OUTER_RADIUS, angle=20)
interior = s3d.at(s3d.extrude("interior", s3d.rect(INNER_WIDTH, INNER_LENGTH, r=INNER_RADIUS), WALL_HEIGHT + 0.2), z=BASE_THICKNESS)
interior = s3d.soften(interior, INNER_RADIUS, angle=20)
case = s3d.cut(case, interior)
bottom_opening = s3d.at(s3d.extrude("bottom opening", s3d.slot(OPENING_LENGTH, OPENING_WIDTH), BASE_THICKNESS + 0.4), y=4.3, z=-0.1)
case = s3d.cut(case, bottom_opening)
end_slot = s3d.at(s3d.extrude("end slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), 0.42), x=-0.0771, y=-7.8, z=0.92, rx=-90)
case = s3d.cut(case, end_slot)
large = s3d.at(s3d.cylinder("large wall opening", LARGE_SIDE_RADIUS * 2, 1.6), x=-2.25, y=7.4, z=0.78, rx=90)
small_a = s3d.at(s3d.cylinder("small wall opening a", SMALL_SIDE_RADIUS_A * 2, 1.6), x=2.05, y=7.4, z=0.76, rx=90)
small_b = s3d.at(s3d.cylinder("small wall opening b", SMALL_SIDE_RADIUS_B * 2, 1.6), x=2.6, y=7.4, z=0.76, rx=90)
case = s3d.cut(case, large, small_a, small_b)
