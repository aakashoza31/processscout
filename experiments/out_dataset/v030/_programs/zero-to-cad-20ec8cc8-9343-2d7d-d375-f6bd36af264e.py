import sand3d as s3d

GUIDE_TOTAL_LENGTH = 80.0
OUTER_RADIUS = 15.0
INNER_RADIUS = 10.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 5.0

half_length = GUIDE_TOTAL_LENGTH / 2
outer_fillet_start = OUTER_RADIUS - FILLET_RADIUS
inner_fillet_end = INNER_RADIUS + FILLET_RADIUS
profile = s3d.poly([
    (inner_fillet_end, 0), (outer_fillet_start, 0),
    (OUTER_RADIUS, FILLET_RADIUS), (OUTER_RADIUS, GUIDE_TOTAL_LENGTH - FILLET_RADIUS),
    (outer_fillet_start, GUIDE_TOTAL_LENGTH), (inner_fillet_end, GUIDE_TOTAL_LENGTH),
    (INNER_RADIUS, GUIDE_TOTAL_LENGTH - FILLET_RADIUS), (INNER_RADIUS, FILLET_RADIUS),
], fillet=0.5)
guide = s3d.revolve("guide", profile)
guide = s3d.at(guide, ry=90, x=-half_length, z=OUTER_RADIUS)