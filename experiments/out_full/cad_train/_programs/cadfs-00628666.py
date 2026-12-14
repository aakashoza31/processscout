import sand3d as s3d
INNER_RADIUS = 2.55
OUTER_RADIUS = 4.55
FLANGE_THICKNESS = 2.0
STEM_HEIGHT = 19.0
FILLET_RADIUS = 0.3
flange = s3d.cylinder("Flange", OUTER_RADIUS * 2, FLANGE_THICKNESS)
stem = s3d.at(s3d.cylinder("Stem", INNER_RADIUS * 2, STEM_HEIGHT), z=FLANGE_THICKNESS)
part = s3d.join(flange, stem)
s3d.fillet(part, FILLET_RADIUS, edges="all")