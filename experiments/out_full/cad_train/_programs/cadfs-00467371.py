import sand3d as s3d

LENGTH = 1000
THICKNESS = 100
HEIGHT = 1000

bar_x = s3d.at(s3d.box("bar_x", LENGTH, THICKNESS, HEIGHT), x=0, y=-(LENGTH - THICKNESS) / 2)
bar_y = s3d.at(s3d.box("bar_y", THICKNESS, LENGTH, HEIGHT), x=-(LENGTH - THICKNESS) / 2, y=0)