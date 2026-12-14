import sand3d as s3d

FLANGE_RADIUS = 4.375
FLANGE_HEIGHT = 1.65
TRANSITION_HEIGHT = 0.1
BODY_RADIUS = 3.4
BODY_HEIGHT = 5.75
LOWER_BORE_RADIUS = 1.1
BORE_RADIUS = 2.725
SCALLOP_CENTER_RADIUS = 2.675
SCALLOP_RADIUS = 0.725

flange_total_height = FLANGE_HEIGHT + TRANSITION_HEIGHT
body_bottom = flange_total_height
part = s3d.cylinder("Part", FLANGE_RADIUS * 2, flange_total_height)
upper_body = s3d.at(s3d.cylinder("Upper body", BODY_RADIUS * 2, BODY_HEIGHT), z=body_bottom)
s3d.join(part, upper_body)
lower_bore = s3d.at(s3d.cylinder("Lower bore", LOWER_BORE_RADIUS * 2, flange_total_height), z=0)
s3d.cut(part, lower_bore)
upper_cavity = s3d.at(s3d.cylinder("Upper cavity", BORE_RADIUS * 2, BODY_HEIGHT), z=body_bottom)
s3d.cut(part, upper_cavity)
scallops = s3d.at(s3d.cylinder("Bore scallop", SCALLOP_RADIUS * 2, BODY_HEIGHT), on=s3d.ring(4, SCALLOP_CENTER_RADIUS, angle=360), z=body_bottom)
s3d.cut(part, scallops)