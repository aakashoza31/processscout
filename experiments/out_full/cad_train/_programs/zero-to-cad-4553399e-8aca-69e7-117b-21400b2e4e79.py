import sand3d as s3d

OVERALL_LENGTH = 100.0
OVERALL_HEIGHT = 40.0
FLANGE_WIDTH = 30.0
FLANGE_THICKNESS = 6.0
WEB_THICKNESS = 8.0
CENTRAL_RECESS_WIDTH = 20.0
CENTRAL_RECESS_DEPTH = 4.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
MARGIN = 4.0

half_h = OVERALL_HEIGHT / 2
half_w = FLANGE_WIDTH / 2
half_web = WEB_THICKNESS / 2
shoulder = half_h - FLANGE_THICKNESS
inner = -half_h + FLANGE_THICKNESS
# Chamfered exterior tips; circular runs round each web-to-flange re-entrant corner.
profile = s3d.poly([
    (-half_w + CHAMFER_DISTANCE, -half_h), (half_w - CHAMFER_DISTANCE, -half_h),
    (half_w, -half_h + CHAMFER_DISTANCE), (half_w, inner - CHAMFER_DISTANCE),
    (half_w - CHAMFER_DISTANCE, inner), (half_web + FILLET_RADIUS, inner),
    s3d.arc(center=(half_web + FILLET_RADIUS, inner + FILLET_RADIUS), r=FILLET_RADIUS, start=270, end=180),
    (half_web, inner + FILLET_RADIUS), (half_web, shoulder - FILLET_RADIUS),
    s3d.arc(center=(half_web + FILLET_RADIUS, shoulder - FILLET_RADIUS), r=FILLET_RADIUS, start=180, end=90),
    (half_web + FILLET_RADIUS, shoulder), (half_w - CHAMFER_DISTANCE, shoulder),
    (half_w, shoulder + CHAMFER_DISTANCE), (half_w, half_h - CHAMFER_DISTANCE),
    (half_w - CHAMFER_DISTANCE, half_h), (-half_w + CHAMFER_DISTANCE, half_h),
    (-half_w, half_h - CHAMFER_DISTANCE), (-half_w, shoulder + CHAMFER_DISTANCE),
    (-half_w + CHAMFER_DISTANCE, shoulder), (-half_web - FILLET_RADIUS, shoulder),
    s3d.arc(center=(-half_web - FILLET_RADIUS, shoulder - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=0),
    (-half_web, shoulder - FILLET_RADIUS), (-half_web, inner + FILLET_RADIUS),
    s3d.arc(center=(-half_web - FILLET_RADIUS, inner + FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=-90),
    (-half_web - FILLET_RADIUS, inner), (-half_w + CHAMFER_DISTANCE, inner),
    (-half_w, inner - CHAMFER_DISTANCE), (-half_w, -half_h + CHAMFER_DISTANCE)
])
body = s3d.extrude("I-section", profile, OVERALL_LENGTH)
recess = s3d.box("central recess", CENTRAL_RECESS_DEPTH, CENTRAL_RECESS_WIDTH, OVERALL_LENGTH * 2)
s3d.cut(body, s3d.at(recess, z=-OVERALL_LENGTH / 2))
s3d.hole(body, HOLE_DIAMETER, depth=FLANGE_THICKNESS + 2 * CHAMFER_DISTANCE, on=[
    s3d.Frame((0, half_h, OVERALL_LENGTH / 2), normal=(0, -1, 0)),
    s3d.Frame((0, -half_h, OVERALL_LENGTH / 2), normal=(0, 1, 0))
])