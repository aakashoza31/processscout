import sand3d as s3d
ARM_LENGTH = 80.0
START_WIDTH = 30.0
END_WIDTH = 20.0
START_HEIGHT = 12.0
END_HEIGHT = 8.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB_SPAN = 40.0
RIB_OFFSET = 20.0
FILLET_RADIUS = 0.5
HOLE_DIAMETER = 5.0
HOLE_OFFSET_Z = 60.0

base = s3d.loft("base", s3d.at(s3d.rect(START_WIDTH, START_HEIGHT), z=0), s3d.at(s3d.rect(END_WIDTH, END_HEIGHT), z=ARM_LENGTH))
s3d.fillet(base, FILLET_RADIUS, edges="end")
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_SPAN), x=START_WIDTH / 2 - RIB_THICKNESS / 2, z=RIB_OFFSET)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=s3d.Frame((0, 0, HOLE_OFFSET_Z), normal=(1, 0, 0)))