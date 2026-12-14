import sand3d as s3d

OUTER_DIAMETER = 25.4
INNER_DIAMETER = 8.1
DEPTH = 7
CHAMFER_WIDTH = 1.1

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
outer_face_radius = outer_radius - CHAMFER_WIDTH
inner_face_radius = inner_radius + CHAMFER_WIDTH
chamfer_depth = CHAMFER_WIDTH
straight_depth = DEPTH - 2 * chamfer_depth

washer = s3d.revolve("Chamfered_Washer", [
    (outer_face_radius, 0),
    (outer_radius, chamfer_depth),
    (outer_radius, chamfer_depth + straight_depth),
    (outer_face_radius, DEPTH),
    (inner_face_radius, DEPTH),
    (inner_radius, chamfer_depth + straight_depth),
    (inner_radius, chamfer_depth),
    (inner_face_radius, 0),
])