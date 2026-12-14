import sand3d as s3d
OUTER_DIAMETER = 60.0
BODY_HEIGHT = 40.0
WALL_THICKNESS = 3.0
TOP_LIP_HEIGHT = 6.0
TOP_LIP_DIAMETER = 70.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
VENT_SLOT_WIDTH = 5.0
VENT_SLOT_HEIGHT = 10.0
VENT_SLOT_COUNT = 4
RIB_THICKNESS = 2.0
RIB_HEIGHT = 12.0
RIB_COUNT = 3
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
body_height_without_lip = BODY_HEIGHT - TOP_LIP_HEIGHT
cavity_bottom = WALL_THICKNESS
cavity_height = BODY_HEIGHT - WALL_THICKNESS - cavity_bottom
vent_depth = WALL_THICKNESS + 0.2
vent_center_radius = outer_radius - WALL_THICKNESS / 2
rib_center_radius = inner_radius - RIB_THICKNESS / 2
body = s3d.cylinder("body", OUTER_DIAMETER, body_height_without_lip)
flange = s3d.at(s3d.cylinder("flange", TOP_LIP_DIAMETER, TOP_LIP_HEIGHT), z=body_height_without_lip)
s3d.join(body, flange)
cavity = s3d.at(s3d.cylinder("cavity", inner_radius * 2, cavity_height), z=cavity_bottom)
s3d.cut(body, cavity)
vents = s3d.at(s3d.box("vent", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, vent_depth), on=s3d.ring(VENT_SLOT_COUNT, vent_center_radius, start=-90, angle=180))
s3d.cut(body, vents)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, rib_center_radius), z=BODY_HEIGHT / 2 - RIB_HEIGHT / 2)
s3d.join(body, ribs)