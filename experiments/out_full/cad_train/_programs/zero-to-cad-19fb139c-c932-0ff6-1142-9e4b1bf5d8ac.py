import sand3d as s3d

BASE_RADIUS = 45.0
NECK_RADIUS = 15.0
HEIGHT = 80.0
SECTION_COUNT = 6
WALL_THICKNESS = 3.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 6.0
HOLE_PATTERN_COUNT = 6
HOLE_OFFSET_RADIUS = 30.0
FLANGE_RADIUS = BASE_RADIUS + 5.0
FLANGE_THICKNESS = 3.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 8.0
TAB_THICKNESS = 5.0

outer = s3d.loft("Reservoir",
    s3d.at(s3d.circle(2 * BASE_RADIUS), z=0),
    s3d.at(s3d.circle(2 * (BASE_RADIUS * 0.85)), z=HEIGHT / 6),
    s3d.at(s3d.circle(2 * (BASE_RADIUS * 0.70)), z=HEIGHT / 3),
    s3d.at(s3d.circle(2 * (BASE_RADIUS * 0.55)), z=HEIGHT / 2),
    s3d.at(s3d.circle(2 * (BASE_RADIUS * 0.40)), z=HEIGHT * 2 / 3),
    s3d.at(s3d.circle(2 * (BASE_RADIUS * 0.25)), z=HEIGHT * 5 / 6),
    s3d.at(s3d.circle(2 * NECK_RADIUS), z=HEIGHT))
inner = s3d.loft("Cavity",
    s3d.at(s3d.circle(2 * (BASE_RADIUS - WALL_THICKNESS)), z=0),
    s3d.at(s3d.circle(2 * ((BASE_RADIUS - WALL_THICKNESS) * 0.85)), z=HEIGHT / 6),
    s3d.at(s3d.circle(2 * ((BASE_RADIUS - WALL_THICKNESS) * 0.70)), z=HEIGHT / 3),
    s3d.at(s3d.circle(2 * ((BASE_RADIUS - WALL_THICKNESS) * 0.55)), z=HEIGHT / 2),
    s3d.at(s3d.circle(2 * ((BASE_RADIUS - WALL_THICKNESS) * 0.40)), z=HEIGHT * 2 / 3),
    s3d.at(s3d.circle(2 * ((BASE_RADIUS - WALL_THICKNESS) * 0.25)), z=HEIGHT * 5 / 6),
    s3d.at(s3d.circle(2 * (NECK_RADIUS - WALL_THICKNESS)), z=HEIGHT))
s3d.cut(outer, inner)
s3d.hole(outer, HOLE_DIAMETER, on=s3d.Frame((HOLE_OFFSET_RADIUS, 0, HEIGHT / 2)))
flange = s3d.at(s3d.cylinder("Flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS), z=HEIGHT - FLANGE_THICKNESS / 2)
s3d.join(outer, flange)
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), x=BASE_RADIUS / 2 - TAB_THICKNESS / 2, z=HEIGHT / 2 - TAB_HEIGHT / 2)
s3d.join(outer, tab)