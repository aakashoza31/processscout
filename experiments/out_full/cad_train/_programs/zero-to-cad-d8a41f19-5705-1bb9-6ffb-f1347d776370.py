import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 5.0
CHAMFER_DISTANCE = 0.5
RIB_HEIGHT = 6.0
RIB_THICKNESS = 3.0

plate = s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH), BRACKET_THICKNESS, taper=0)
# The four sloping perimeter faces are a 45-degree inset with a 0.5 mm top offset.
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")
rib = s3d.extrude("rib", s3d.poly([(0, 0), (RIB_THICKNESS, 0), (0, RIB_HEIGHT)]), RIB_THICKNESS)
rib = s3d.at(rib, x=0, y=0, z=BRACKET_THICKNESS - CHAMFER_DISTANCE)
s3d.join(plate, rib)