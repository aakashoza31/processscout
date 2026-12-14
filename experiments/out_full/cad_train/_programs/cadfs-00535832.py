import sand3d as s3d

OUTER_HALF = 30.0
LENGTH = 1000.0
EXTRUSION_OFFSET = 25.0
SLOT_MOUTH_HALF = 3.15
SLOT_CAVITY_HALF = 5.15
SLOT_MOUTH_DEPTH = 2.5
SLOT_CAVITY_DEPTH = 8.0
CORNER_HOLE_OFFSET = 25.0
CORNER_HOLE_RADIUS = 3.0
INNER_HOLE_OFFSET = 15.0
INNER_HOLE_RADIUS = 2.5
FILLET_RADIUS = 2.0

body = s3d.at(s3d.box("Extrusion", 2 * OUTER_HALF, 2 * OUTER_HALF, LENGTH), z=EXTRUSION_OFFSET)
mouth_depth = SLOT_MOUTH_DEPTH + 4.0
cavity_depth = SLOT_CAVITY_DEPTH + 4.0
mouth_y = OUTER_HALF - (SLOT_MOUTH_DEPTH - 4.0) / 2.0
cavity_y = OUTER_HALF - cavity_depth / 2.0 + 2.0
mouth_tool = s3d.box("slot mouth", 2 * SLOT_MOUTH_HALF, mouth_depth, LENGTH + 8.0)
cavity_tool = s3d.box("slot cavity", 2 * SLOT_CAVITY_HALF, cavity_depth, LENGTH + 8.0)
mouth0 = s3d.at(mouth_tool, y=mouth_y, z=EXTRUSION_OFFSET - 4.0)
cavity0 = s3d.at(cavity_tool, y=cavity_y, z=EXTRUSION_OFFSET - 4.0)
mouth90 = s3d.transform(s3d.copy(mouth0), rz=90)
cavity90 = s3d.transform(s3d.copy(cavity0), rz=90)
mouth180 = s3d.transform(s3d.copy(mouth0), rz=180)
cavity180 = s3d.transform(s3d.copy(cavity0), rz=180)
mouth270 = s3d.transform(s3d.copy(mouth0), rz=270)
cavity270 = s3d.transform(s3d.copy(cavity0), rz=270)
body = s3d.cut(body, mouth0, cavity0, mouth90, cavity90, mouth180, cavity180, mouth270, cavity270)
s3d.hole(body, 2 * CORNER_HOLE_RADIUS, depth=LENGTH + 8.0, on=s3d.grid(2, 2, 2 * CORNER_HOLE_OFFSET, 2 * CORNER_HOLE_OFFSET, on=body.face("top")))
s3d.hole(body, 2 * INNER_HOLE_RADIUS, depth=LENGTH + 8.0, on=s3d.grid(2, 2, 2 * INNER_HOLE_OFFSET, 2 * INNER_HOLE_OFFSET, on=body.face("top")))
s3d.fillet(body, FILLET_RADIUS, edges="side")