import sand3d as s3d
OUTER_MAJOR_RADIUS = 372.5
OUTER_MINOR_RADIUS = 229.27
INNER_MAJOR_RADIUS = 355.0
INNER_MINOR_RADIUS = 211.77
BASE_THICKNESS = 3.0
RAISED_THICKNESS = 2.0
BASE_OFFSET = 25.0
EDGE_ROUND = 0.8
bottom = s3d.extrude("bottom", s3d.ellipse(2 * (OUTER_MAJOR_RADIUS - EDGE_ROUND), 2 * (OUTER_MINOR_RADIUS - EDGE_ROUND)), EDGE_ROUND)
wall = s3d.extrude("wall", s3d.ellipse(2 * OUTER_MAJOR_RADIUS, 2 * OUTER_MINOR_RADIUS), BASE_THICKNESS - 2 * EDGE_ROUND)
s3d.at(wall, z=EDGE_ROUND)
top = s3d.extrude("top", s3d.ellipse(2 * (OUTER_MAJOR_RADIUS - EDGE_ROUND), 2 * (OUTER_MINOR_RADIUS - EDGE_ROUND)), EDGE_ROUND)
s3d.at(top, z=BASE_THICKNESS - EDGE_ROUND)
raised = s3d.extrude("raised", s3d.ellipse(2 * INNER_MAJOR_RADIUS, 2 * INNER_MINOR_RADIUS), RAISED_THICKNESS)
s3d.at(raised, z=BASE_THICKNESS)
s3d.join(bottom, wall, top, raised)
s3d.at(bottom, z=0)