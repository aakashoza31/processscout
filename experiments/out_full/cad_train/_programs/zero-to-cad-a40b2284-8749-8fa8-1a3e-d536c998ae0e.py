import sand3d as s3d

PULLEY_THICKNESS = 15.0
HUB_RADIUS = 12.0
RIM_OUTER_RADIUS = 30.0
TOOTH_HEIGHT = 8.0
TOOTH_WIDTH = 20.0
KEYWAY_WIDTH = 4.0
KEYWAY_DEPTH = 2.0
FILLET_RADIUS = 1.0
CHAMFER_WIDTH = 0.5
TOOTH_OVERLAP = 0.3

keyway_x = HUB_RADIUS - KEYWAY_DEPTH / 2
tooth_x = RIM_OUTER_RADIUS + TOOTH_HEIGHT / 2 - TOOTH_OVERLAP

pulley = s3d.cylinder("Pulley", 2 * RIM_OUTER_RADIUS, PULLEY_THICKNESS)
keyway = s3d.at(s3d.box("Keyway cutter", KEYWAY_DEPTH + 2, PULLEY_THICKNESS, KEYWAY_WIDTH), x=keyway_x, z=-KEYWAY_WIDTH / 2)
s3d.cut(pulley, keyway)
tooth = s3d.at(s3d.box("Tooth", TOOTH_HEIGHT, PULLEY_THICKNESS, TOOTH_WIDTH), x=tooth_x, z=-TOOTH_WIDTH / 2)
s3d.fillet(tooth, FILLET_RADIUS, edges="side")
s3d.join(pulley, tooth)
s3d.chamfer(pulley, CHAMFER_WIDTH, edges="all")