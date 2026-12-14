import sand3d as s3d
OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 8.0
HEX_PITCH = 12.0
HEX_ROWS = 3
HEX_COLS = 4
HOLE_DIAMETER = 3.0
CORNER_HOLE_DIAMETER = 4.0
CORNER_HOLE_OFFSET = 8.0
CHAMFER_DISTANCE = 2.0

base = s3d.extrude("Base", s3d.poly([(-38, -30), (38, -30), (40, -28), (40, 28), (38, 30), (-38, 30), (-40, 28), (-40, -28)]), PLATE_THICKNESS)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS)
s3d.join(base, rib)
row_pitch = HEX_PITCH * 0.866
outer_rows = s3d.grid(4, 1, HEX_PITCH).move(y=row_pitch).merge if False else None
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(4, 1, HEX_PITCH).move(y=row_pitch))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(4, 1, HEX_PITCH).move(y=-row_pitch))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(5, 1, HEX_PITCH))
s3d.hole(base, CORNER_HOLE_DIAMETER, on=[(32, 22), (-32, 22), (32, -22), (-32, -22)])