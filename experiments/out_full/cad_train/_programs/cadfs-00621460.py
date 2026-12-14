import sand3d as s3d

SLEEVE_DIAMETER = 25.4
ROD_DIAMETER = 12.7
SLEEVE_DEPTH = 101.6
ROD_DEPTH = 190.5
OFFSET_DISTANCE = 25.4

sleeve_radius = SLEEVE_DIAMETER / 2
rod_radius = ROD_DIAMETER / 2
s3d.revolve("ParametricSleeveAndRod", [(0, 0), (rod_radius, 0), (rod_radius, ROD_DEPTH), (sleeve_radius, ROD_DEPTH), (sleeve_radius, ROD_DEPTH + SLEEVE_DEPTH), (0, ROD_DEPTH + SLEEVE_DEPTH)])