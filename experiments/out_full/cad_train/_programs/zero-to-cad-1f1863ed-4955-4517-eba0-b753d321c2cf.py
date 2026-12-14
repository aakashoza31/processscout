import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
PLATE_THICKNESS = 8.0
EMBOSS_HEIGHT = 2.0
EMBOSS_FEATURE_RADIUS = 5.0
EMBOSS_RADIUS = 40.0
EMBOSS_COUNT = 12
CHAMFER_DISTANCE = 1.0
CENTRAL_BOSS_HEIGHT = 3.0
CENTRAL_BOSS_DIAMETER = 10.0
POCKET_HEIGHT = 2.0
POCKET_OFFSET = 5.0
RIB_WIDTH = 4.0
RIB_THICKNESS = 2.0
RIB_LENGTH = 30.0

pocket_radius = INNER_DIAMETER / 2 + POCKET_OFFSET
outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
chamfer_amount = CHAMFER_DISTANCE / 2
hex_radius = EMBOSS_FEATURE_RADIUS / 2
boolean_margin = 0.01

plate = s3d.extrude("plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
s3d.hole(plate, INNER_DIAMETER, depth=PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(pocket_radius * 2), depth=POCKET_HEIGHT, on=plate.face("top"))

rib_depth = RIB_THICKNESS + boolean_margin
rib_x = s3d.at(s3d.box("rib_x", RIB_LENGTH, RIB_WIDTH, rib_depth), z=-RIB_THICKNESS)
rib_y = s3d.at(s3d.box("rib_y", RIB_WIDTH, RIB_LENGTH, rib_depth), z=-RIB_THICKNESS)
s3d.join(plate, rib_x, rib_y)
boss = s3d.cylinder("boss", CENTRAL_BOSS_DIAMETER, CENTRAL_BOSS_HEIGHT)
s3d.join(plate, boss)

def emboss():
    feature = s3d.extrude("emboss", s3d.polygon(6, hex_radius * 2), EMBOSS_HEIGHT)
    return s3d.chamfer(feature, chamfer_amount, edges="side")

pad = emboss()
pads = s3d.at(pad, on=s3d.ring(EMBOSS_COUNT, EMBOSS_RADIUS))
s3d.join(plate, pads)
