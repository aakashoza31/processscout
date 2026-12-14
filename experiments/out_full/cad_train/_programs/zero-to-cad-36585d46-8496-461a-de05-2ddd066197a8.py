import sand3d as s3d
LEG_LENGTH = 80.0
LEG_WIDTH = 30.0
THICKNESS = 5.0
EXTRUSION_DEPTH = 30.0
INNER_FILLET_RADIUS = 3.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_FROM_CORNER = 40.0
POCKET_WIDTH = 15.0
POCKET_DEPTH = 10.0

profile = s3d.poly([
    (0, INNER_FILLET_RADIUS),
    s3d.arc(center=(INNER_FILLET_RADIUS, INNER_FILLET_RADIUS), r=INNER_FILLET_RADIUS, start=180, end=270),
    (LEG_WIDTH, 0),
    (LEG_WIDTH, THICKNESS),
    (THICKNESS, THICKNESS),
    (THICKNESS, LEG_LENGTH),
    (0, LEG_LENGTH),
])
part = s3d.extrude("L_bracket", profile, EXTRUSION_DEPTH)
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((HOLE_OFFSET_FROM_CORNER / 2, EXTRUSION_DEPTH / 2, EXTRUSION_DEPTH / 2), normal=(0, 1, 0)))
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((EXTRUSION_DEPTH / 2, HOLE_OFFSET_FROM_CORNER / 2, EXTRUSION_DEPTH / 2), normal=(1, 0, 0)))
horizontal_pocket = s3d.at(s3d.box("horizontal_pocket", POCKET_WIDTH, POCKET_DEPTH, EXTRUSION_DEPTH + THICKNESS), x=LEG_WIDTH - POCKET_WIDTH / 2, y=THICKNESS / 2, z=-THICKNESS / 2)
vertical_pocket = s3d.at(s3d.box("vertical_pocket", POCKET_DEPTH, POCKET_WIDTH, EXTRUSION_DEPTH + THICKNESS), x=THICKNESS / 2, y=LEG_LENGTH - POCKET_WIDTH / 2, z=-THICKNESS / 2)
s3d.cut(part, horizontal_pocket, vertical_pocket)
s3d.transform(part, x=-LEG_WIDTH / 2, y=-LEG_LENGTH / 2)