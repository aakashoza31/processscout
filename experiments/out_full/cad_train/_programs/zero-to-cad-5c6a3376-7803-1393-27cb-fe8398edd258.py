import sand3d as s3d

LENGTH_X = 80
LENGTH_Y = 70
THICKNESS = 10
BAR_WIDTH = 12

plate = s3d.extrude("L bar", s3d.poly([(-LENGTH_X/2, -LENGTH_Y/2), (-LENGTH_X/2+BAR_WIDTH, -LENGTH_Y/2), (-LENGTH_X/2+BAR_WIDTH, LENGTH_Y/2-BAR_WIDTH), (LENGTH_X/2, LENGTH_Y/2-BAR_WIDTH), (LENGTH_X/2, LENGTH_Y/2), (-LENGTH_X/2, LENGTH_Y/2)]), THICKNESS)
s3d.chamfer(plate, 1, edges="all")