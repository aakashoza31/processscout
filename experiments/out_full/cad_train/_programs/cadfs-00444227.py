import sand3d as s3d
import math
OUTER_RADIUS = 56.5
RIM_RADIUS = 52.5
FIELD_RADIUS = 49.0
BASE_THICKNESS = 4.0
RIM_HEIGHT = 2.0
INNER_RING_HEIGHT = 1.0
EDGE_BEVEL = 0.75
ENGRAVING_BEVEL = 0.15
BAR_WIDTH = 2.2
BAR_HEIGHT = 1.5
BAR_END_RADIUS = 0.9
MOTIF_LEVELS = 5

coin = s3d.cylinder("Coin blank", OUTER_RADIUS * 2, BASE_THICKNESS)
outer = s3d.tube("Outer rim", OUTER_RADIUS * 2, RIM_RADIUS * 2, RIM_HEIGHT)
outer = s3d.at(outer, z=BASE_THICKNESS)
inner = s3d.tube("Inner circular rim", RIM_RADIUS * 2, FIELD_RADIUS * 2, INNER_RING_HEIGHT)
inner = s3d.at(inner, z=BASE_THICKNESS)
s3d.join(coin, outer, inner)

def bar(start, end, name):
    x0, y0 = start
    x1, y1 = end
    dx = x1 - x0
    dy = y1 - y0
    length = math.sqrt(dx * dx + dy * dy)
    angle = math.degrees(math.atan2(dy, dx))
    midx = (x0 + x1) / 2
    midy = (y0 + y1) / 2
    ob = s3d.box(name, length, BAR_WIDTH, BAR_HEIGHT)
    ob = s3d.at(ob, x=midx, y=midy, z=BASE_THICKNESS, rz=angle)
    s3d.chamfer(ob, ENGRAVING_BEVEL)
    s3d.join(coin, ob)

right_levels = [-22.0, -19.5, -17.0, -13.0, 13.0, 17.0, 19.5, 22.0]
for index, y in enumerate(right_levels):
    inset = abs(y) * 0.12
    bar((4.0 + inset, y), (42.5 - inset, y), "Radial bar %02d" % index)
slopes = [((-14.0, 42.24), (1.7, 14.5)), ((-7.0, 43.95), (3.9, 18.8)), ((3.5, 44.36), (7.5, 22.0)), ((9.0, 43.58), (9.7, 23.9)), ((19.0, 40.24), (15.2, 28.6)), ((-14.0, -42.24), (1.7, -14.5)), ((-8.0, -43.77), (4.0, -18.7)), ((3.0, -44.40), (7.6, -21.9)), ((8.0, -43.77), (10.5, -23.8)), ((18.0, -40.70), (14.8, -26.9))]
for index, (start, end) in enumerate(slopes):
    bar(start, end, "Sloping bar %02d" % index)
central_length = 86.0
central_angle = math.radians(43.0)
central_end = (central_length * math.cos(central_angle) / 2, central_length * math.sin(central_angle) / 2)
bar((-central_end[0], -central_end[1]), central_end, "Central diagonal")
s3d.chamfer(coin, EDGE_BEVEL, angle=30)