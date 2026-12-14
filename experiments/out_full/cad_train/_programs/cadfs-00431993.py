import sand3d as s3d

LENGTH = 87 - (-87)
HEIGHT = 20.25 - (-20.25)
THICKNESS = 9

plate = s3d.box("Plate", LENGTH, THICKNESS, HEIGHT)
plate = s3d.at(plate, z=0)