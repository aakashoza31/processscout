import sand3d as s3d

OUTER_BASE_WIDTH = 80.0
OUTER_BASE_HEIGHT = 80.0
OUTER_MID_WIDTH = 70.0
OUTER_MID_HEIGHT = 70.0
OUTER_TOP_WIDTH = 60.0
OUTER_TOP_HEIGHT = 60.0
CASE_HEIGHT = 30.0
GEAR_BASE_WIDTH = 40.0
GEAR_MID_WIDTH = 30.0
GEAR_TOP_WIDTH = 20.0
GEAR_HEIGHT = 20.0
VENT_RADIUS = 5.0
VENT_SPACING = 15.0
CHAMFER_DISTANCE = 0.8
RIB_THICKNESS = 2.0
RIB_HEIGHT = CASE_HEIGHT - 4.0

case = s3d.loft("OuterCase",
    s3d.at(s3d.rect(OUTER_BASE_WIDTH, OUTER_BASE_HEIGHT)),
    s3d.at(s3d.rect(OUTER_MID_WIDTH, OUTER_MID_HEIGHT), z=CASE_HEIGHT / 2),
    s3d.at(s3d.rect(OUTER_TOP_WIDTH, OUTER_TOP_HEIGHT), z=CASE_HEIGHT))
pocket = s3d.loft("GearPocket",
    s3d.at(s3d.rect(GEAR_BASE_WIDTH, GEAR_BASE_WIDTH)),
    s3d.at(s3d.rect(GEAR_MID_WIDTH, GEAR_MID_WIDTH), z=GEAR_HEIGHT / 2),
    s3d.at(s3d.rect(GEAR_TOP_WIDTH, GEAR_TOP_WIDTH), z=GEAR_HEIGHT))
s3d.cut(case, pocket)
rib = s3d.box("InteriorRib", OUTER_TOP_WIDTH - 10, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, z=2.0)
rib_cross = s3d.transform(s3d.copy(rib), rz=90)
s3d.join(case, rib, rib_cross)
s3d.hole(case, 2 * VENT_RADIUS, on=s3d.grid(1, 1).move(x=-VENT_SPACING, y=-VENT_SPACING))