import sand3d as s3d

FLANGE_DIAMETER = 80.0
FLANGE_THICKNESS = 8.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
SILICONE_MARGIN = 2.0
SILICONE_THICKNESS = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 30.0
EDGE_CHAMFER = 1.0
flange = s3d.cylinder("Flange", FLANGE_DIAMETER, FLANGE_THICKNESS)
rib = s3d.extrude("Rib", s3d.circle(FLANGE_DIAMETER + 2 * RIB_WIDTH), RIB_HEIGHT)
rib = s3d.at(rib, z=FLANGE_THICKNESS)
rib = s3d.cut(rib, s3d.at(s3d.cylinder("Rib inner", FLANGE_DIAMETER, RIB_HEIGHT), z=FLANGE_THICKNESS))
s3d.join(flange, rib)
silicone = s3d.cylinder("Silicone", FLANGE_DIAMETER + 2 * RIB_WIDTH + 2 * SILICONE_MARGIN, 4 * SILICONE_THICKNESS)
silicone = s3d.at(silicone, z=FLANGE_THICKNESS + RIB_HEIGHT - 2 * SILICONE_THICKNESS)
s3d.join(flange, silicone)
s3d.hole(flange, HOLE_DIAMETER, depth=FLANGE_THICKNESS + 2, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))