import sand3d as s3d

LEG_WIDTH = 30.0
THICKNESS = 10.0
SHORT_LEG_LENGTH = 60.0
LONG_LEG_LENGTH = 80.0
GUSSET_WIDTH = 20.0
GUSSET_HEIGHT = 30.0
GUSSET_DEPTH = 3.0
GUSSET_CUT_RADIUS = 5.0
HOLE_GRID_X = 25.0
HOLE_GRID_Z = 25.0
HOLE_EDGE_MARGIN = 12.0
SCREW_CLEARANCE = 5.0
TAP_DIAMETER = 4.5
INNER_FILLET_RADIUS = 3.0

profile = s3d.poly([(-47.5, 30), (17.5, 30), (17.5, 0), (47.5, 0), (47.5, 60), (-47.5, 60)], fillet=INNER_FILLET_RADIUS)
bracket = s3d.extrude("Bracket", profile, THICKNESS, both=True)
bracket = s3d.transform(bracket, rx=90)
s3d.hole(bracket, GUSSET_CUT_RADIUS * 2, on=s3d.Frame((32.5, 0, 13)), depth=13)
pocket = s3d.at(s3d.box("Gusset pocket tool", GUSSET_DEPTH + THICKNESS, GUSSET_WIDTH, GUSSET_HEIGHT), x=46, z=-5)
s3d.cut(bracket, pocket)
hole_z = SHORT_LEG_LENGTH / 2 - HOLE_EDGE_MARGIN
frames = [s3d.Frame((32.5 + x, -THICKNESS / 2, z), normal=(0, -1, 0), up=(0, 0, 1)) for x in (-HOLE_GRID_X / 2, HOLE_GRID_X / 2) for z in (hole_z - HOLE_GRID_Z / 2, hole_z + HOLE_GRID_Z / 2)]
s3d.hole(bracket, SCREW_CLEARANCE, on=frames)
