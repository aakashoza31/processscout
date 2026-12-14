import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
RETAINER_HEIGHT = 30.0
WALL_THICKNESS = 5.0
SPLIT_GAP = 4.0
SPLIT_ANGLE = 12.0
RELIEF_DEPTH = 1.0
RELIEF_MARGIN = 2.0
KNURL_DEPTH = 2.0
KNURL_HEIGHT = RETAINER_HEIGHT
KNURL_WIDTH = 2.0
KNURL_COUNT = 24
outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
slot_center_radius = inner_radius + (outer_radius - inner_radius) / 2
base = s3d.cylinder("retainer", OUTER_DIAMETER, RETAINER_HEIGHT)
relief = s3d.at(s3d.cylinder("relief", INNER_DIAMETER - 2 * RELIEF_MARGIN, RELIEF_DEPTH), z=RETAINER_HEIGHT - RELIEF_DEPTH)
s3d.cut(base, relief)
slot = s3d.at(s3d.box("split", SPLIT_GAP, RETAINER_HEIGHT, OUTER_DIAMETER), x=slot_center_radius, z=-WALL_THICKNESS, rz=SPLIT_ANGLE / 2)
s3d.cut(base, slot)
tooth = s3d.at(s3d.box("tooth", KNURL_DEPTH, KNURL_WIDTH, KNURL_HEIGHT), x=outer_radius - KNURL_DEPTH / 2)
s3d.join(base, s3d.at(tooth, on=s3d.ring(KNURL_COUNT, 0)))