import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
BELLOWS_HEIGHT = 60.0
RIB_COUNT = 12
RIB_THICKNESS = 2.0
RIB_RADIAL_EXTENSION = 5.0
FILLET_RADIUS = 0.5
OUTLET_RADIUS = 5.0
OUTLET_ANGLE = 45.0

wall = s3d.at(s3d.tube("wall", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, BELLOWS_HEIGHT), z=BELLOWS_HEIGHT)
rib_radial_length = RIB_RADIAL_EXTENSION + (OUTER_RADIUS - INNER_RADIUS)
rib_center_radius = INNER_RADIUS + rib_radial_length / 2
ribs = s3d.at(s3d.box("rib", rib_radial_length, RIB_THICKNESS, BELLOWS_HEIGHT + 0.01), on=s3d.ring(RIB_COUNT, rib_center_radius), z=0)
s3d.join(wall, ribs)
outlet_position = (INNER_RADIUS + OUTER_RADIUS) / 2
s3d.hole(wall, 2 * OUTLET_RADIUS, depth=BELLOWS_HEIGHT + BELLOWS_HEIGHT + 0.01 + 2, on=s3d.Frame((outlet_position, 0, BELLOWS_HEIGHT)).turn(rz=OUTLET_ANGLE))