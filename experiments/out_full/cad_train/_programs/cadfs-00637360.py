import sand3d as s3d

RAIL_LENGTH = 349.25
RAIL_WIDTH = 34.8996
RAIL_HEIGHT = 45.466
BORE_RADIUS = 9.7282
BORE_HEIGHT = 20.44
EDGE_RADIUS = 1.016
CROWN_RADIUS = 9.2964
CROWN_HALF_SPAN = 9.12
CROWN_CENTER_Z = RAIL_HEIGHT - 1.778

rail = s3d.extrude("Rail", s3d.poly([
    (0, -RAIL_WIDTH / 2), (0, RAIL_WIDTH / 2),
    (-CROWN_CENTER_Z, RAIL_WIDTH / 2),
    (-CROWN_CENTER_Z, CROWN_HALF_SPAN),
    s3d.arc(center=(-CROWN_CENTER_Z, 0), r=CROWN_RADIUS, start=-90, end=90),
    (-CROWN_CENTER_Z, -RAIL_WIDTH / 2),
]), RAIL_LENGTH, both=True)
rail = s3d.transform(rail, ry=90)
s3d.hole(rail, 2 * BORE_RADIUS,
         on=s3d.Frame((0, 0, BORE_HEIGHT), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.chamfer(rail, EDGE_RADIUS, angle=25)