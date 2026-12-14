import sand3d as s3d

WIDTH = 2 * 31.5
HEIGHT = 2 * 15
DEPTH = 77.5
NOTCH_WIDTH = 2 * 10
NOTCH_TOP_FROM_BOTTOM = 15 - 2.1

part = s3d.extrude("NotchedExtrusion", s3d.poly([(-WIDTH / 2, 0), (-NOTCH_WIDTH / 2, 0), (-NOTCH_WIDTH / 2, NOTCH_TOP_FROM_BOTTOM), (NOTCH_WIDTH / 2, NOTCH_TOP_FROM_BOTTOM), (NOTCH_WIDTH / 2, 0), (WIDTH / 2, 0), (WIDTH / 2, HEIGHT), (-WIDTH / 2, HEIGHT)]), DEPTH, both=True)
part = s3d.at(part, rx=90, z=HEIGHT / 2)