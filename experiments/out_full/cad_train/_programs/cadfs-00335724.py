import sand3d as s3d

LENGTH = 1300
HEIGHT = 93
THICKNESS = 0.7
OFFSET_DISTANCE = 25

plate = s3d.at(s3d.box("ExtrudedRectangle", LENGTH, HEIGHT, THICKNESS), z=0)