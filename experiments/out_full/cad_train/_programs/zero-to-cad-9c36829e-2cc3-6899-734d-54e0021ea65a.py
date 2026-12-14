import sand3d as s3d

OUTER_DIAMETER = 80
WALL_THICKNESS = 5
LENGTH = 70
SPLIT_WIDTH = 2
LIP_THICKNESS = 3
LIP_LENGTH = 5
LIP_FILLET = 1
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 6
HOLE_SPACING = 40
RIB_WIDTH = 20
RIB_HEIGHT = 10
RIB_THICKNESS = 4
RIB_HOLE_DIAMETER = 4

body = s3d.cylinder("clamp", OUTER_DIAMETER, LENGTH)
s3d.cut(body, s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, LENGTH - WALL_THICKNESS), z=WALL_THICKNESS))
slot = s3d.at(s3d.box("split", SPLIT_WIDTH, OUTER_DIAMETER * 1.2, LENGTH), x=OUTER_DIAMETER / 2 - SPLIT_WIDTH / 2, z=0)
s3d.cut(body, slot)
lip = s3d.at(s3d.tube("lip", OUTER_DIAMETER + 2 * LIP_THICKNESS, OUTER_DIAMETER, LIP_LENGTH), z=LENGTH - LIP_LENGTH)
s3d.join(body, lip)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING), depth=LENGTH)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=OUTER_DIAMETER / 2, z=LENGTH / 2 - RIB_HEIGHT / 2)
s3d.hole(rib, RIB_HOLE_DIAMETER, on=s3d.Frame((OUTER_DIAMETER / 2, 0, LENGTH / 2), normal=(1, 0, 0)), depth=RIB_THICKNESS)
s3d.join(body, rib)
s3d.chamfer(body, CHAMFER_SIZE, angle=20)