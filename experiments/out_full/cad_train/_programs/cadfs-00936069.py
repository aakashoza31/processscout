import sand3d as s3d

HOLE_RADIUS = 8.5
OUTER_RADIUS = 11.0
EXTRUSION_DEPTH = 3.0
EXTRUSION_OFFSET = 25.0

# Rounded control points of the three source circular arcs, recentered on the bounding box.
profile = s3d.poly([
    (-OUTER_RADIUS, 0),
    s3d.arc(through=(7.78, -7.78), to=(0, OUTER_RADIUS)),
    s3d.arc(through=(-2.12, 11.47), to=(-3.83, 12.79)),
    s3d.arc(through=(-9.09, 7.33), to=(-OUTER_RADIUS, 0)),
])
part = s3d.extrude("Part", profile, EXTRUSION_DEPTH)
s3d.hole(part, 2 * HOLE_RADIUS)
s3d.at(part, x=0.01, y=-0.91, z=0)