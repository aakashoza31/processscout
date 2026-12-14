import sand3d as s3d
import math

GEAR_OUTER_RADIUS = 45.0
GEAR_INNER_RADIUS = 30.0
GEAR_HEIGHT = 12.0
TOOTH_COUNT = 20
TOOTH_DEPTH = 4.0
CHAMFER_SIZE = 0.5
TAB_COUNT = 8
TAB_WIDTH = 6.0
TAB_HEIGHT = 3.0

TOOTH_WIDTH = 0.8 * (2 * math.pi * GEAR_INNER_RADIUS / TOOTH_COUNT)

gear = s3d.extrude("Gear", s3d.circle(2 * GEAR_OUTER_RADIUS), GEAR_HEIGHT)
s3d.hole(gear, 2 * GEAR_INNER_RADIUS)
cutters = s3d.at(
    s3d.box("Tooth cutter", TOOTH_WIDTH, TOOTH_DEPTH, GEAR_HEIGHT + 2),
    on=s3d.ring(TOOTH_COUNT, GEAR_INNER_RADIUS + TOOTH_DEPTH / 2),
    z=-1,
)
s3d.cut(gear, cutters)
s3d.chamfer(gear, CHAMFER_SIZE, angle=30)

tabs = s3d.at(
    s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, GEAR_HEIGHT),
    on=s3d.ring(TAB_COUNT, GEAR_OUTER_RADIUS + TAB_HEIGHT / 2),
)
s3d.join(gear, tabs)