import sand3d as s3d
import math

BASE_RADIUS = 30.0
BASE_HEIGHT = 10.0
TAPER_HEIGHT = 5.0
TOP_RADIUS = 20.0
TOP_HEIGHT = 5.0
BORE_RADIUS = 5.0
CHAMFER_DIST = 1.0
MARK_WIDTH = 2.0
MARK_HEIGHT = 4.0
MARK_DEPTH = 1.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = 2.0

total_height = BASE_HEIGHT + TAPER_HEIGHT + TOP_HEIGHT
body = s3d.revolve("knob", [(0, 0), (BASE_RADIUS, 0), (BASE_RADIUS, BASE_HEIGHT), (TOP_RADIUS, BASE_HEIGHT + TAPER_HEIGHT), (TOP_RADIUS, total_height), (0, total_height)])
s3d.hole(body, BORE_RADIUS * 2)
slot = s3d.at(s3d.box("slot cutter", BASE_RADIUS * 2, SLOT_WIDTH, SLOT_DEPTH + 2 * CHAMFER_DIST), x=BASE_RADIUS, z=BASE_HEIGHT / 2)
s3d.cut(body, slot)
s3d.chamfer(body, CHAMFER_DIST, edges="cut", angle=1)
mark = s3d.box("top mark", MARK_WIDTH, MARK_HEIGHT, MARK_DEPTH)
marks = s3d.at(mark, on=s3d.ring(4, TOP_RADIUS - MARK_DEPTH / 2).move(z=total_height))
s3d.join(body, marks)
