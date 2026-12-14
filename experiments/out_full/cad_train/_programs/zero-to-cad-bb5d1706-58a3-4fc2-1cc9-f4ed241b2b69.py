import sand3d as s3d

KNOB_OUTER_RADIUS = 25.0
KNOB_HEIGHT = KNOB_OUTER_RADIUS + 5.0
CLIP_HOLE_DIAMETER = 6.0
RIB_RADIUS = 12.0
RIB_HEIGHT = 4.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.8
CUTTER_EXTRA_DEPTH = 1.0
RIB_OVERLAP = 0.2

body = s3d.cylinder("Knob", 2 * KNOB_OUTER_RADIUS, KNOB_HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="top")
s3d.hole(body, CLIP_HOLE_DIAMETER, depth=KNOB_HEIGHT - RIB_OVERLAP, on=body.face("bottom"))
rib = s3d.at(s3d.cylinder("Top rib", 2 * RIB_RADIUS, RIB_HEIGHT + RIB_OVERLAP), z=KNOB_HEIGHT - RIB_OVERLAP)
s3d.chamfer(rib, CHAMFER_DISTANCE, edges="top")
s3d.join(body, rib)