import sand3d as s3d

HALF_WIDTH = 423
INNER_HALF_WIDTH = 410
BOTTOM_Y = -20
SHOULDER_Y = -6
TOP_Y = 20
EXTRUSION_DEPTH = 1983
RECESS_DEPTH = 13
HOLE_RADIUS = 10
HOLE_X = -360
HOLE_Z_1 = 58.5
HOLE_Z_2 = -13.5

body = s3d.extrude("DoorBody", s3d.poly([(-HALF_WIDTH, BOTTOM_Y), (HALF_WIDTH, BOTTOM_Y), (HALF_WIDTH, SHOULDER_Y), (INNER_HALF_WIDTH, SHOULDER_Y), (INNER_HALF_WIDTH, TOP_Y), (-INNER_HALF_WIDTH, TOP_Y), (-INNER_HALF_WIDTH, SHOULDER_Y), (-HALF_WIDTH, SHOULDER_Y)]), EXTRUSION_DEPTH)
body = s3d.at(body, z=EXTRUSION_DEPTH / 2)
recess = s3d.box("FrontRecess", 2 * INNER_HALF_WIDTH, TOP_Y - SHOULDER_Y, RECESS_DEPTH)
recess = s3d.at(recess, y=(TOP_Y + SHOULDER_Y) / 2, z=EXTRUSION_DEPTH - RECESS_DEPTH / 2)
body = s3d.cut(body, recess)
holes = s3d.cylinder("SideHoleTool", 2 * HOLE_RADIUS, TOP_Y - BOTTOM_Y)
holes = s3d.at(holes, x=HOLE_X, y=TOP_Y, z=EXTRUSION_DEPTH / 2 + HOLE_Z_1, rx=90)
holes2 = s3d.copy(holes)
holes2 = s3d.at(holes2, z=EXTRUSION_DEPTH / 2 + HOLE_Z_2 - HOLE_Z_1)
body = s3d.cut(body, holes, holes2)
body = s3d.transform(body, z=-EXTRUSION_DEPTH / 2)