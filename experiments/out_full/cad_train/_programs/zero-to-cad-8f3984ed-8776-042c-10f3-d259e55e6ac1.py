import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 60.0
THICKNESS = 8.0
EDGE_MARGIN = 5.0
VENT_WIDTH = 6.0
VENT_HEIGHT = 10.0
VENT_SPACING = 12.0
BOSS_DIAMETER = 15.0
BOSS_DEPTH = 4.0
CHAMFER_DIST = 2.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 4.0

plate = s3d.extrude("plate", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT), THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST, angle=30)
vents = s3d.extrude("vents", s3d.rect(VENT_WIDTH, VENT_HEIGHT), THICKNESS + 2 * CHAMFER_DIST)
vents = s3d.at(vents, on=s3d.grid(5, 4, VENT_SPACING, VENT_SPACING), z=-CHAMFER_DIST)
s3d.cut(plate, vents)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_DEPTH), z=-BOSS_DEPTH)
plate = s3d.join(plate, boss)
across_x = s3d.at(s3d.box("rib_x", OVERALL_WIDTH - 2 * EDGE_MARGIN, RIB_WIDTH, RIB_THICKNESS), z=-4 - RIB_THICKNESS)
across_y = s3d.at(s3d.box("rib_y", RIB_WIDTH, OVERALL_HEIGHT - 2 * EDGE_MARGIN, RIB_THICKNESS), z=-6 - RIB_THICKNESS)
s3d.join(plate, across_x, across_y)