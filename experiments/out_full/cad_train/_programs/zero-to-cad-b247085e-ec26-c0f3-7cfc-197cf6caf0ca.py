import sand3d as s3d

OUTER_DIAMETER = 60
WALL_THICKNESS = 5
RAIL_LENGTH = 80
KNURL_HEIGHT = 2
KNURL_WIDTH = 4
KNURL_SPACING_ANGLE = 15
RIB_WIDTH = 6
RIB_HEIGHT = 2

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
rail = s3d.at(s3d.tube("Rail", OUTER_DIAMETER, OUTER_DIAMETER - 2 * WALL_THICKNESS, RAIL_LENGTH), z=RAIL_LENGTH / 2)
tooth = s3d.at(s3d.box("knurl tooth", KNURL_HEIGHT, KNURL_WIDTH, RAIL_LENGTH), x=KNURL_HEIGHT / 2, y=outer_radius + KNURL_HEIGHT / 2)
teeth = s3d.at(tooth, on=s3d.ring(360 // KNURL_SPACING_ANGLE, 0))
rib = s3d.at(s3d.box("internal rib", RIB_HEIGHT, RIB_WIDTH, RAIL_LENGTH), x=RIB_HEIGHT / 2, y=inner_radius - RIB_HEIGHT / 2)
s3d.join(rail, teeth, rib)