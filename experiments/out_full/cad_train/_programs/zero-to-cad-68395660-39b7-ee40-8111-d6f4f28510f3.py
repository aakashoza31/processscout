import sand3d as s3d
GEAR_OUTER_DIA = 80.0
GEAR_INNER_DIA = 30.0
GEAR_WIDTH = 20.0
RIB_HEIGHT = 8.0
TOOTH_HEIGHT = 10.0
TOOTH_WIDTH = 5.0
NUM_TEETH = 24
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 8.0
KEYWAY_LENGTH = 30.0
CHAMFER_DIST = 1.0
outer_radius = GEAR_OUTER_DIA / 2
inner_radius = GEAR_INNER_DIA / 2
rib_radius = outer_radius + RIB_HEIGHT
tooth_center_radius = outer_radius + TOOTH_HEIGHT / 2
body = s3d.cylinder("GearBody", rib_radius * 2, GEAR_WIDTH)
teeth = s3d.at(s3d.box("Tooth", TOOTH_HEIGHT, TOOTH_WIDTH, GEAR_WIDTH), on=s3d.ring(NUM_TEETH, tooth_center_radius))
s3d.join(body, teeth)
s3d.hole(body, GEAR_INNER_DIA, depth=GEAR_WIDTH)
keyway = s3d.at(s3d.box("KeywayCutter", KEYWAY_DEPTH, KEYWAY_WIDTH, GEAR_WIDTH), x=inner_radius - KEYWAY_DEPTH / 2)
s3d.cut(body, keyway)
s3d.chamfer(body, CHAMFER_DIST, edges="top")