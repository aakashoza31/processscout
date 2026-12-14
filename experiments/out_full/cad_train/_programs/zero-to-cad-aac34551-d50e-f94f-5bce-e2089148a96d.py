import sand3d as s3d

VERTICAL_LEG_LENGTH = 80.0
HORIZONTAL_LEG_LENGTH = 70.0
CHANNEL_WIDTH = 25.0
WALL_THICKNESS = 1.0
CORNER_FILLET = 2.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 2.0
HOLE_SPACING = 10.0
STAGGER_OFFSET = 5.0

outer = s3d.extrude("L_Channel", s3d.poly([(-47.5, -52.5), (47.5, -52.5), (47.5, 27.5), (-22.5, 27.5), (-22.5, 52.5), (-47.5, 52.5)]), CHANNEL_WIDTH)
cavity = s3d.at(s3d.extrude("Inner_Cavity", s3d.poly([(-46.5, -51.5), (46.5, -51.5), (46.5, 26.5), (-21.5, 26.5), (-21.5, 51.5), (-46.5, 51.5)]), CHANNEL_WIDTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.hole(outer, HOLE_DIAMETER, on=s3d.grid(1, 10, 0, HOLE_SPACING).move(x=-35, y=-1.5))
s3d.hole(outer, HOLE_DIAMETER, on=s3d.grid(3, 1, 2 * HOLE_SPACING).move(x=3.5, y=15))
s3d.hole(outer, HOLE_DIAMETER, on=s3d.grid(3, 1, 2 * HOLE_SPACING).move(x=13.5, y=20))
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)
