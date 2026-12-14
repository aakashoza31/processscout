import sand3d as s3d

SHAFT_DIAMETER = 30.0
SHAFT_LENGTH = 40.0
COLLAR_INNER_DIAMETER = 35.0
COLLAR_OUTER_DIAMETER = 55.0
COLLAR_LENGTH = 30.0
RIB_AXIAL_LENGTH = 4.0
RIB_CIRCUM_WIDTH = 2.0
RIB_DEPTH = 5.0
RIB_COUNT = 8
FILLET_RADIUS = 2.0

shaft_r = SHAFT_DIAMETER / 2
collar_inner_r = COLLAR_INNER_DIAMETER / 2
collar_outer_r = COLLAR_OUTER_DIAMETER / 2
total_height = SHAFT_LENGTH + COLLAR_LENGTH + RIB_AXIAL_LENGTH
s3d.revolve("turned_part", [(0, 0), (shaft_r - FILLET_RADIUS, 0), s3d.arc(center=(shaft_r - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=270, end=360), (shaft_r, SHAFT_LENGTH), (collar_inner_r, SHAFT_LENGTH), (collar_inner_r, SHAFT_LENGTH + COLLAR_LENGTH), (collar_outer_r, SHAFT_LENGTH + COLLAR_LENGTH), (collar_outer_r, total_height), (0, total_height)])