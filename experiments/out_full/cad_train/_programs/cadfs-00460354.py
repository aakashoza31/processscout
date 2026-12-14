import sand3d as s3d
import math
BASE_RADIUS = 20.0
BASE_HEIGHT = 10.0
TAB_INNER_RADIUS = 16.0
TAB_HALF_WIDTH = 1.5
TAB_HEIGHT = 2.0
TAB_COUNT = 7
base = s3d.cylinder("Part", BASE_RADIUS * 2, BASE_HEIGHT)
outer_angle = math.degrees(math.asin(TAB_HALF_WIDTH / BASE_RADIUS))
inner_angle = math.degrees(math.asin(TAB_HALF_WIDTH / TAB_INNER_RADIUS))
profile = s3d.poly([
    s3d.arc(center=(0, 0), r=BASE_RADIUS, start=90 - outer_angle, end=90 + outer_angle),
    (TAB_HALF_WIDTH, math.sqrt(TAB_INNER_RADIUS ** 2 - TAB_HALF_WIDTH ** 2)),
    s3d.arc(center=(0, 0), r=TAB_INNER_RADIUS, start=90 + inner_angle, end=90 - inner_angle),
    (-TAB_HALF_WIDTH, math.sqrt(TAB_INNER_RADIUS ** 2 - TAB_HALF_WIDTH ** 2)),
])
tabs = s3d.at(s3d.extrude("Tab", profile, TAB_HEIGHT), on=s3d.ring(TAB_COUNT, 0).move(z=BASE_HEIGHT))
s3d.join(base, tabs)