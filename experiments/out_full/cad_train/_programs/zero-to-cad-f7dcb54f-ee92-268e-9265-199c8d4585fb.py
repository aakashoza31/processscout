import sand3d as s3d

CAP_OUTER_DIA = 30.0
CAP_HEIGHT = 20.0
WALL_THICKNESS = 3.0
CLEARANCE_HOLE_DIA = 4.0
EDGE_RADIUS = 0.8
KNURL_DEPTH = 1.0
KNURL_PITCH = 2.0
KNURL_BASE_RADIUS = 0.5
CHAMFER_SIZE = 0.5
NOTCH_WIDTH = 5.0
NOTCH_HEIGHT = 3.0
NOTCH_OFFSET = 2.0

outer_radius = CAP_OUTER_DIA / 2
inner_radius = outer_radius - WALL_THICKNESS
knurl_count = int(CAP_HEIGHT / KNURL_PITCH)
body = s3d.cylinder("Cap", CAP_OUTER_DIA, CAP_HEIGHT)
s3d.fillet(body, EDGE_RADIUS, edges="top")
cavity = s3d.cylinder("cavity", inner_radius * 2, CAP_HEIGHT + 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=-WALL_THICKNESS)
s3d.cut(body, cavity)
knurls = s3d.at(s3d.cylinder("knurl", KNURL_BASE_RADIUS * 2, KNURL_DEPTH), on=s3d.ring(knurl_count, outer_radius))
s3d.join(body, knurls)
notch = s3d.box("notch", NOTCH_WIDTH, WALL_THICKNESS + 0.1, NOTCH_HEIGHT)
notch = s3d.at(notch, x=outer_radius - WALL_THICKNESS / 2 - NOTCH_WIDTH / 2, z=CAP_HEIGHT / 2 - NOTCH_HEIGHT / 2)
s3d.cut(body, notch)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")