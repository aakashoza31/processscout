import sand3d as s3d

OUTER_DIAMETER = 30.0
INNER_DIAMETER = 15.0
COUPLER_LENGTH = 50.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
RIB_SPACING = 10.0
COUNTERBORE_DIAMETER = 25.0
COUNTERBORE_DEPTH = 10.0
BASE_FILLET_RADIUS = 1.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
counterbore_radius = COUNTERBORE_DIAMETER / 2
floor_z = COUPLER_LENGTH - COUNTERBORE_DEPTH

coupler = s3d.revolve("Coupler", [
    (inner_radius + BASE_FILLET_RADIUS, 0),
    (outer_radius - BASE_FILLET_RADIUS, 0),
    (outer_radius, BASE_FILLET_RADIUS),
    (outer_radius, 2.5),
    (outer_radius + RIB_HEIGHT, 2.5),
    (outer_radius + RIB_HEIGHT, 7.5),
    (outer_radius, 7.5),
    (outer_radius, 12.5),
    (outer_radius + RIB_HEIGHT, 12.5),
    (outer_radius + RIB_HEIGHT, 17.5),
    (outer_radius, 17.5),
    (outer_radius, 22.5),
    (outer_radius + RIB_HEIGHT, 22.5),
    (outer_radius + RIB_HEIGHT, 27.5),
    (outer_radius, 27.5),
    (outer_radius, 32.5),
    (outer_radius + RIB_HEIGHT, 32.5),
    (outer_radius + RIB_HEIGHT, 37.5),
    (outer_radius, 37.5),
    (outer_radius, 42.5),
    (outer_radius + RIB_HEIGHT, 42.5),
    (outer_radius + RIB_HEIGHT, 47.5),
    (outer_radius, 47.5),
    (outer_radius, COUPLER_LENGTH),
    (counterbore_radius, COUPLER_LENGTH),
    (counterbore_radius, floor_z),
    (inner_radius, floor_z),
    (inner_radius, BASE_FILLET_RADIUS),
    (inner_radius + BASE_FILLET_RADIUS, 0),
])