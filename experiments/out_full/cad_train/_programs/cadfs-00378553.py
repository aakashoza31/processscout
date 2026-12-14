import sand3d as s3d

OUTER_RADIUS = 9.27
INNER_RADIUS = 6.56
WALL_HEIGHT = 25.4
CENTER_SPACING = 18.53
RIB_WIDTH = 2.34
RIB_LENGTH = OUTER_RADIUS - INNER_RADIUS
RIB_COUNT = 3

half_spacing = CENTER_SPACING / 2
centres = [s3d.Frame((0, half_spacing, 0)), s3d.Frame((0, -half_spacing, 0))]
outer = s3d.at(s3d.cylinder("outer", 2 * OUTER_RADIUS, WALL_HEIGHT), on=centres[0])
other_outer = s3d.at(s3d.cylinder("other outer", 2 * OUTER_RADIUS, WALL_HEIGHT), on=centres[1])
s3d.join(outer, other_outer)
s3d.hole(outer, 2 * INNER_RADIUS, on=centres)

def rib_set(y):
    rib = s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), WALL_HEIGHT)
    rib = s3d.at(rib, x=INNER_RADIUS + RIB_LENGTH / 2)
    return s3d.at(rib, on=s3d.ring(RIB_COUNT, 0, on=s3d.Frame((0, y, 0))))

s3d.join(outer, rib_set(half_spacing), rib_set(-half_spacing))