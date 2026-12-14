import sand3d as s3d

LEG_LENGTH_X = 80.0
LEG_LENGTH_Y = 60.0
THICKNESS = 8.0
WIDTH = 12.0
RIB_HEIGHT = 4.0
RIB_WIDTH = LEG_LENGTH_X
FILLET_RADIUS = 3.0
CLEARANCE_HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
EDGE_GAP = 10.0

vertical = s3d.at(s3d.box("vertical leg", THICKNESS, LEG_LENGTH_Y, WIDTH), x=-LEG_LENGTH_X / 2 + THICKNESS / 2)
horizontal = s3d.at(s3d.box("horizontal leg", LEG_LENGTH_X, THICKNESS, WIDTH), y=-LEG_LENGTH_Y / 2 + THICKNESS / 2)
part = s3d.join(vertical, horizontal)
rib = s3d.at(s3d.box("top rib", RIB_WIDTH, THICKNESS, RIB_HEIGHT), y=-LEG_LENGTH_Y / 2 + THICKNESS / 2, z=WIDTH)
s3d.join(part, rib)
hole_frames = s3d.grid(3, 1, HOLE_SPACING, on=s3d.Frame((-LEG_LENGTH_X / 2 + EDGE_GAP, -LEG_LENGTH_Y / 2 + THICKNESS, WIDTH + RIB_HEIGHT - CLEARANCE_HOLE_DIAMETER / 2), normal=(0, 1, 0), up=(1, 0, 0)))
s3d.hole(part, CLEARANCE_HOLE_DIAMETER, depth=THICKNESS + CLEARANCE_HOLE_DIAMETER, on=hole_frames)