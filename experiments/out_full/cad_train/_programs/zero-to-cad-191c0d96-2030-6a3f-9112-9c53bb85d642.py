import sand3d as s3d
import math
OUTER_FLAT = 80.0
THICKNESS = 10.0
OUTER_FILLET = 3.0
CENTRAL_HOLE_DIA = 20.0
CENTRAL_CHAMFER = 1.0
RIB_WIDTH = 6.0
RIB_DEPTH = 2.0
PATTERN_HOLE_DIA = 5.0
PATTERN_SPACING = 20.0
MARGIN = 10.0
outer_radius = OUTER_FLAT / (2 * math.cos(math.radians(30)))
plate = s3d.extrude("plate", s3d.polygon(6, outer_radius), THICKNESS)
s3d.fillet(plate, OUTER_FILLET, edges="side")
s3d.hole(plate, CENTRAL_HOLE_DIA, csk=(CENTRAL_HOLE_DIA + 2 * CENTRAL_CHAMFER, 90))
s3d.pocket(plate, s3d.rect(outer_radius * 2, RIB_WIDTH), depth=RIB_DEPTH, on=plate.face("top"))
s3d.pocket(plate, s3d.rect(RIB_WIDTH, outer_radius * 2), depth=RIB_DEPTH, on=plate.face("top"))
s3d.hole(plate, PATTERN_HOLE_DIA, on=[(-16,-16), (-16,4), (-16,24), (4,-16), (4,4), (4,24), (24,-16), (24,4), (24,24)])