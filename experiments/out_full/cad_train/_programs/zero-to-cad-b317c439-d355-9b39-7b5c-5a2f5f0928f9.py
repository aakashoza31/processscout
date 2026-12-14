import sand3d as s3d

FLANGE_LENGTH = 100
FLANGE_WIDTH = 60
PLATE_THICKNESS = 8
WEB_WIDTH = 20
WEB_HEIGHT = 30
FILLET_RADIUS = 1.5
GROOVE_WIDTH = 8
GROOVE_DEPTH = 2
HOLE_DIAMETER = 5.5
HOLE_OFFSET_FACTOR = 0.33
CHAMFER_DISTANCE = 1

plate = s3d.box("plate", FLANGE_LENGTH, FLANGE_WIDTH, PLATE_THICKNESS)
web_profile = s3d.poly([
    (-49, -10), (49, -10), (50, -9), (50, 8.5),
    s3d.arc(center=(48.5, 8.5), r=FILLET_RADIUS, start=0, end=90),
    s3d.arc(center=(-48.5, 8.5), r=FILLET_RADIUS, start=90, end=180),
    (-50, 8.5), (-50, -9),
])
web = s3d.extrude("web", web_profile, WEB_HEIGHT)
web = s3d.at(web, z=PLATE_THICKNESS)
s3d.join(plate, web)
groove = s3d.box("groove", FLANGE_LENGTH - 2 * GROOVE_WIDTH, WEB_WIDTH - 2 * GROOVE_WIDTH, GROOVE_DEPTH + PLATE_THICKNESS)
groove = s3d.at(groove, z=PLATE_THICKNESS + WEB_HEIGHT - GROOVE_DEPTH)
s3d.cut(plate, groove)
s3d.hole(plate, HOLE_DIAMETER, on=[(-FLANGE_LENGTH * HOLE_OFFSET_FACTOR, 0), (FLANGE_LENGTH * (1 - HOLE_OFFSET_FACTOR), 0)])