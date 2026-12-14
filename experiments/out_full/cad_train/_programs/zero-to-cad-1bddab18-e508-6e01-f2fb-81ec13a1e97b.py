import sand3d as s3d

RAIL_LENGTH = 80.0
RAIL_HEIGHT = 20.0
RAIL_THICKNESS = 5.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 12.0
HOLE_OFFSET_FROM_START = 10.0
HOLE_DEPTH = 4.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5

base = s3d.extrude("Base", s3d.rect(RAIL_LENGTH, RAIL_HEIGHT), RAIL_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")
s3d.fillet(base, FILLET_RADIUS, edges="top")
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RAIL_HEIGHT), RIB_HEIGHT), z=RAIL_THICKNESS)
rail = s3d.join(base, rib)
usable_length = RAIL_LENGTH - 2 * HOLE_OFFSET_FROM_START
num_holes = int(usable_length // HOLE_SPACING) + 1
hole_positions = [HOLE_OFFSET_FROM_START + i * HOLE_SPACING - RAIL_LENGTH / 2 for i in range(num_holes)]
frames = [s3d.Frame((x, 0, RAIL_THICKNESS + RIB_HEIGHT)).turn() for x in hole_positions]
s3d.hole(rail, HOLE_DIAMETER, depth=HOLE_DEPTH, on=frames)