import sand3d as s3d

SHAFT_RADIUS = 19.05
SLEEVE_RADIUS = 38.1
SHAFT_DEPTH = 203.2
SLEEVE_DEPTH = 101.6

shaft = s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_DEPTH)
sleeve = s3d.tube("sleeve", SLEEVE_RADIUS * 2, SHAFT_RADIUS * 2, SLEEVE_DEPTH)
s3d.at(sleeve, z=(SHAFT_DEPTH - SLEEVE_DEPTH) / 2)
s3d.join(shaft, sleeve)