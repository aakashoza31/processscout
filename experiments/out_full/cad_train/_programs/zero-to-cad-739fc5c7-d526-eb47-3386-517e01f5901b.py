import sand3d as s3d

OUTER_WIDTH = 60.0
OUTER_HEIGHT = 60.0
LENGTH = 40.0
BORE_DIAMETER = 20.0
RIB_WIDTH = 8.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 6.0
CHAMFER_DISTANCE = 5.0

body = s3d.extrude("Main body", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), LENGTH, taper=0)
# The straight upper taper is the five-millimetre perimeter bevel.
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")
s3d.hole(body, BORE_DIAMETER, depth=LENGTH)
# Countersink on the upper face: the source widens from 10 to 15 mm radius over 5 mm.
s3d.hole(body, BORE_DIAMETER, depth=LENGTH, csk=(BORE_DIAMETER + 2 * CHAMFER_DISTANCE, 90))
# Four radial bottom ribs are fused into the body.
rib = s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT)
s3d.at(rib, x=OUTER_WIDTH / 2 + RIB_HEIGHT / 2)
s3d.join(body, rib)
rib = s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT)
s3d.at(rib, x=-(OUTER_WIDTH / 2 + RIB_HEIGHT / 2))
s3d.join(body, rib)
rib = s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
s3d.at(rib, y=OUTER_HEIGHT / 2 + RIB_HEIGHT / 2)
s3d.join(body, rib)
rib = s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
s3d.at(rib, y=-(OUTER_HEIGHT / 2 + RIB_HEIGHT / 2))
s3d.join(body, rib)