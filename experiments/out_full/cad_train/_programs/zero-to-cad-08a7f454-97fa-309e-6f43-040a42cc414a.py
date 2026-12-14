import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_LENGTH = 60.0
PLATE_THICKNESS = 10.0
RECESS_DEPTH = 6.0
RECESS_WIDTH = 40.0
RECESS_HEIGHT = 30.0
FILLET_RADIUS = 0.2
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0

base = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH), PLATE_THICKNESS)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RECESS_WIDTH, RIB_THICKNESS), RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, rib)
profile = s3d.poly([
    (-RECESS_WIDTH / 2, -RECESS_HEIGHT / 2),
    (-RECESS_WIDTH * 0.4, -RECESS_HEIGHT / 2),
    s3d.spline([
        (-RECESS_WIDTH * 0.4, -RECESS_HEIGHT / 2),
        (-RECESS_WIDTH * 0.32, -RECESS_HEIGHT / 2),
        (-RECESS_WIDTH * 0.16, -RECESS_HEIGHT * 0.25),
        (0, 0),
        (RECESS_WIDTH * 0.16, -RECESS_HEIGHT * 0.25),
        (RECESS_WIDTH * 0.32, -RECESS_HEIGHT / 2),
        (RECESS_WIDTH * 0.4, -RECESS_HEIGHT / 2),
    ]),
    (-RECESS_WIDTH / 2, -RECESS_HEIGHT / 2),
])
pocket_tool = s3d.extrude("Recess cutter", profile, RECESS_DEPTH + 1)
pocket_tool = s3d.at(pocket_tool, z=PLATE_THICKNESS + RIB_HEIGHT - RECESS_DEPTH)
s3d.cut(base, pocket_tool)
s3d.hole(base, HOLE_DIAMETER, depth=PLATE_THICKNESS + RIB_HEIGHT + 2, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.fillet(base, FILLET_RADIUS, edges="side")