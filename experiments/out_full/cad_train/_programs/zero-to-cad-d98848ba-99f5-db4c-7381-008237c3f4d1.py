import sand3d as s3d
HANDLE_SIZE = 80.0
HANDLE_THICKNESS = 20.0
WALL_THICKNESS = 2.0
OUTER_FILLET_RADIUS = 1.0
CENTRAL_HOLE_DIAMETER = 20.0
KNURL_DIAMETER = 2.0
KNURL_DEPTH = 0.5
KNURL_SPACING = 8.0
outer = s3d.extrude("Handle", s3d.rect(HANDLE_SIZE, HANDLE_SIZE, r=OUTER_FILLET_RADIUS), HANDLE_THICKNESS)
inner = s3d.at(s3d.box("InnerVoid", HANDLE_SIZE - 2 * WALL_THICKNESS, HANDLE_SIZE - 2 * WALL_THICKNESS, HANDLE_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, inner)
s3d.hole(outer, CENTRAL_HOLE_DIAMETER)
margin = WALL_THICKNESS + KNURL_DIAMETER
count = int((HANDLE_SIZE - 2 * margin) // KNURL_SPACING) + 1
cutters = s3d.at(s3d.cylinder("Knurl cutter", KNURL_DIAMETER, KNURL_DEPTH), z=HANDLE_THICKNESS - KNURL_DEPTH)
cutters = s3d.at(cutters, on=s3d.grid(count, count, KNURL_SPACING, KNURL_SPACING).move(x=-(count - 1) * KNURL_SPACING / 2, y=-(count - 1) * KNURL_SPACING / 2))
s3d.cut(outer, cutters)