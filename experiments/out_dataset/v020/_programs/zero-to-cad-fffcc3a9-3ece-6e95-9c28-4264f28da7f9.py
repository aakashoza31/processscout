import sand3d as s3d

SPACER_THICKNESS = 10.0
OUTER_RADIUS = 30.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 6.0
RIB_RADIAL_EXTENSION = 6.0
RIB_CIRC_WIDTH = 8.0
HOLE_DIAMETER = 5.0
CHAMFER_DISTANCE = 0.5
OVERLAP = 0.5

rib_center_x = OUTER_RADIUS + RIB_RADIAL_EXTENSION / 2 - OVERLAP
plate = s3d.cylinder("Spacer", 2 * OUTER_RADIUS, SPACER_THICKNESS)
s3d.join(plate, s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=SPACER_THICKNESS))
rib = s3d.at(s3d.box("Rib", RIB_RADIAL_EXTENSION, RIB_CIRC_WIDTH, SPACER_THICKNESS), x=rib_center_x)
s3d.join(plate, rib, s3d.transform(s3d.copy(rib), mirror="x"))
s3d.hole(plate, HOLE_DIAMETER, depth=SPACER_THICKNESS + BOSS_HEIGHT - 3.0, on=plate.face("bottom"))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")