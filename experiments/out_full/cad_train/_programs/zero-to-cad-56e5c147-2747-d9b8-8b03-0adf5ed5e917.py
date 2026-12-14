import sand3d as s3d

LEG_A = 80
LEG_B = 60
WALL_THICKNESS = 8
THICKNESS = 10
FILLET_RADIUS = 30
HOLE_DIAMETER = 5
HOLE_SPACING = 20

solid = s3d.box("Horizontal leg", LEG_A, WALL_THICKNESS, THICKNESS)
vertical = s3d.box("Vertical leg", WALL_THICKNESS, LEG_B, THICKNESS)
s3d.join(solid, vertical)
pocket = s3d.box("Pocket cutter", LEG_A - 2 * WALL_THICKNESS, WALL_THICKNESS - 2, THICKNESS)
s3d.cut(solid, pocket)
s3d.hole(solid, HOLE_DIAMETER, on=[(HOLE_SPACING / 2, WALL_THICKNESS / 2)])
corner = s3d.at(s3d.cylinder("Rounded inner corner", FILLET_RADIUS * 2, THICKNESS), x=0, y=0)
s3d.join(solid, corner)