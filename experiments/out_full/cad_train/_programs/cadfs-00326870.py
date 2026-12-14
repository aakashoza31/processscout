import sand3d as s3d

WIDTH = 20.0
MAIN_DEPTH = 5.0
FLANGE_DEPTH = 0.5
FLANGE_SPAN = 14.5

main = s3d.extrude("main", s3d.poly([(-4.5, -4.5), (10, -4.5), (10, 0), (0, 0), (0, 10), (-4.5, 10)]), MAIN_DEPTH, on=s3d.Frame((0, 0, FLANGE_DEPTH)))
bottom_flange = s3d.extrude("bottom flange", s3d.rect(WIDTH, 5.5), FLANGE_DEPTH, on=s3d.Frame((0, -7.25, 0)))
left_flange = s3d.extrude("left flange", s3d.rect(5.5, FLANGE_SPAN), FLANGE_DEPTH, on=s3d.Frame((-7.25, 2.75, 0)))
s3d.join(main, bottom_flange, left_flange)