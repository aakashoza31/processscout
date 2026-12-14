import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
SLEEVE_LENGTH = 70.0
SPLIT_GAP = 2.0
SET_SCREW_DIAMETER = 5.0
SET_SCREW_DEPTH = 10.0
sleeve = s3d.tube("Sleeve", OUTER_DIAMETER, INNER_DIAMETER, SLEEVE_LENGTH)
sleeve = s3d.cut(sleeve, s3d.box("Split slot cutter", SLEEVE_LENGTH + 4.0, SPLIT_GAP, OUTER_DIAMETER + 4.0))
screw = s3d.at(s3d.cylinder("Set screw cutter", SET_SCREW_DIAMETER, SET_SCREW_DEPTH), y=INNER_DIAMETER / 2.0 + (OUTER_DIAMETER - INNER_DIAMETER) / 4.0, z=0, ry=90)
sleeve = s3d.cut(sleeve, screw)