import sand3d as s3d

LENGTH = 2.0 * 20.89
HEIGHT = 2.0 * 8.25
RAIL_HEIGHT = 8.25 - 7.77
PLATE_DEPTH = 1.0
RAIL_DEPTH = 1.5

panel = s3d.extrude("ParametricPanel", s3d.poly([(-HEIGHT / 2, 0), (HEIGHT / 2, 0), (HEIGHT / 2, RAIL_DEPTH), (HEIGHT / 2 - RAIL_HEIGHT, RAIL_DEPTH), (HEIGHT / 2 - RAIL_HEIGHT, PLATE_DEPTH), (-HEIGHT / 2 + RAIL_HEIGHT, PLATE_DEPTH), (-HEIGHT / 2 + RAIL_HEIGHT, RAIL_DEPTH), (-HEIGHT / 2, RAIL_DEPTH)]), LENGTH, both=True)
s3d.transform(panel, rx=90, rz=90)